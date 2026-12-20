"""
11761 - Image and Video Analysis - Proyecto 1: conteo de personas en la playa.

Código base. Ya está hecho:
  - Leer las imágenes y las anotaciones exportadas de makesense.ai (CSV único).
  - Ejecutar tu algoritmo sobre cada imagen.
  - Validar: MSE del conteo (por imagen) y accuracy por persona (emparejando puntos).
  - Guardar resultados (CSV) e imágenes de depuración con anotaciones y detecciones.

Lo que te toca a ti, marcado con TODO:
  - build_background(): modelo de fondo (solo si usas el camino A, la playa "vacía").
  - preprocess():       normalización / suavizado.
  - detect_people():    el algoritmo. Debe devolver una lista de puntos (x, y), uno por persona.

Uso:
    python p1_crowd_counting.py --images carpeta_imagenes --annotations labels.csv
    python p1_crowd_counting.py --images carpeta_imagenes --annotations labels.csv --radius 15 --roi mascara.png

Requisitos: pip install opencv-python numpy
"""

import argparse
import csv
import os
from collections import defaultdict

import cv2
import numpy as np

IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff")


# --------------------------------------------------------------------------------------
# Parámetros del algoritmo. Ponlos aquí para poder citarlos en el informe y cambiarlos
# sin tocar el código. Añade los que necesites.
# --------------------------------------------------------------------------------------
CONFIG = {
    # Ejemplos (no se usan en ningún sitio todavía):
    # "gaussian_sigma": 2.0,
    # "min_area": 20,
    # "max_area": 2000,
}


# ======================================================================================
# 1. Carga de datos
# ======================================================================================
def load_images(folder):
    """Devuelve un dict {nombre_fichero: imagen BGR} con todas las imágenes de la carpeta."""
    images = {}
    for name in sorted(os.listdir(folder)):
        if name.lower().endswith(IMAGE_EXTENSIONS):
            img = cv2.imread(os.path.join(folder, name), cv2.IMREAD_COLOR)
            if img is None:
                print(f"[aviso] No se pudo leer {name}")
                continue
            images[name] = img
    if not images:
        raise SystemExit(f"No hay imágenes en {folder}")
    return images


def _is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False


def load_annotations(csv_path, label="Person"):
    """
    Lee el CSV único exportado por makesense.ai con anotaciones de tipo Point.
    Formato esperado por fila (con o sin cabecera):
        label_name, point_x, point_y, image_name, image_width, image_height
    Devuelve un dict {nombre_imagen: [(x, y), ...]}.
    """
    points = defaultdict(list)
    with open(csv_path, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if len(row) < 4 or not (_is_number(row[1]) and _is_number(row[2])):
                continue  # cabecera o fila vacía
            if row[0].strip() != label:
                continue
            points[row[3].strip()].append((float(row[1]), float(row[2])))
    return dict(points)


def load_roi(path, shape):
    """Máscara de región de interés (blanco = playa). Si no hay, se usa la imagen entera."""
    if path is None:
        return np.full(shape[:2], 255, dtype=np.uint8)
    roi = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if roi is None:
        raise SystemExit(f"No se pudo leer la máscara {path}")
    if roi.shape != shape[:2]:
        roi = cv2.resize(roi, (shape[1], shape[0]), interpolation=cv2.INTER_NEAREST)
    return np.where(roi > 127, 255, 0).astype(np.uint8)


# ======================================================================================
# 2. Algoritmo (TU PARTE)
# ======================================================================================
def build_background(images):
    """
    TODO (opcional, camino A): construir la imagen de la playa "vacía" a partir de
    todas las imágenes (mismo tamaño, misma cámara).

    images: lista de imágenes BGR.
    Devuelve: una imagen del mismo tamaño, o None si no usas modelo de fondo.
    """
    return None


def preprocess(image, config):
    """
    TODO: preprocesado (espacio de color, normalización de iluminación, suavizado...).
    Recuerda: si restas un fondo, aplica al fondo exactamente lo mismo que a la imagen.

    Devuelve la imagen preprocesada.
    """
    return image


def detect_people(image, background, roi, config):
    """
    TODO: EL ALGORITMO. Localizar a cada persona de la imagen.

    image:      imagen ya preprocesada.
    background: fondo preprocesado (o None si no usas fondo).
    roi:        máscara uint8 (255 = zona válida de playa).
    config:     el dict CONFIG.

    Devuelve: lista de puntos [(x, y), ...], un punto por persona detectada
              (por ejemplo, el centroide de cada componente válida).
              El conteo es simplemente len(lista).

    Consejo: guarda imágenes intermedias (máscaras, diferencias...) mientras
    desarrollas; te servirán para entender fallos y para la presentación.
    """
    detections = []
    return detections


# ======================================================================================
# 3. Validación
# ======================================================================================
def match_points(gt, pred, radius):
    """
    Emparejamiento uno a uno entre anotaciones (gt) y detecciones (pred).
    Se aceptan pares a distancia <= radius, empezando por los más cercanos (greedy).
    Devuelve (TP, FP, FN, lista_de_pares).
    """
    if len(gt) == 0 or len(pred) == 0:
        return 0, len(pred), len(gt), []
    gt_arr = np.asarray(gt, dtype=float)
    pred_arr = np.asarray(pred, dtype=float)
    dist = np.linalg.norm(gt_arr[:, None, :] - pred_arr[None, :, :], axis=2)

    candidates = np.argwhere(dist <= radius)
    order = np.argsort(dist[candidates[:, 0], candidates[:, 1]])
    used_gt, used_pred, pairs = set(), set(), []
    for i, j in candidates[order]:
        if i not in used_gt and j not in used_pred:
            used_gt.add(i)
            used_pred.add(j)
            pairs.append((int(i), int(j)))

    tp = len(pairs)
    return tp, len(pred) - tp, len(gt) - tp, pairs


def person_metrics(tp, fp, fn):
    """Accuracy = TP / (TP + FP + FN): en conteo no existen verdaderos negativos."""
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    accuracy = tp / (tp + fp + fn) if tp + fp + fn else 1.0
    return precision, recall, accuracy


# ======================================================================================
# 4. Visualización
# ======================================================================================
def draw_debug(image, gt, pred, pairs, path):
    """Verde = anotación, rojo = detección, amarillo = pareja emparejada."""
    vis = image.copy()
    for x, y in gt:
        cv2.circle(vis, (int(round(x)), int(round(y))), 6, (0, 255, 0), 2)
    for x, y in pred:
        cv2.drawMarker(vis, (int(round(x)), int(round(y))), (0, 0, 255),
                       cv2.MARKER_CROSS, 10, 2)
    for i, j in pairs:
        p1 = tuple(int(round(v)) for v in gt[i])
        p2 = tuple(int(round(v)) for v in pred[j])
        cv2.line(vis, p1, p2, (0, 255, 255), 1)
    cv2.putText(vis, f"GT={len(gt)}  Pred={len(pred)}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imwrite(path, vis)


# ======================================================================================
# 5. Programa principal
# ======================================================================================
def main():
    parser = argparse.ArgumentParser(description="Conteo de personas en la playa (P1)")
    parser.add_argument("--images", required=True, help="Carpeta con las imágenes")
    parser.add_argument("--annotations", required=True, help="CSV exportado de makesense.ai")
    parser.add_argument("--output", default="results", help="Carpeta de salida")
    parser.add_argument("--radius", type=float, default=15.0,
                        help="Distancia máxima (px) para considerar una detección correcta")
    parser.add_argument("--roi", default=None, help="Máscara opcional de la zona de playa")
    args = parser.parse_args()

    os.makedirs(args.output, exist_ok=True)
    images = load_images(args.images)
    annotations = load_annotations(args.annotations)

    missing = [n for n in images if n not in annotations]
    if missing:
        print(f"[aviso] {len(missing)} imagen(es) sin anotaciones; se asume 0 personas: {missing}")

    first = next(iter(images.values()))
    roi = load_roi(args.roi, first.shape)

    background = build_background(list(images.values()))
    if background is not None:
        background = preprocess(background, CONFIG)

    rows = []
    total_tp = total_fp = total_fn = 0
    squared_errors = []

    for name, image in images.items():
        gt = annotations.get(name, [])
        processed = preprocess(image, CONFIG)
        image_roi = roi if roi.shape == image.shape[:2] else load_roi(args.roi, image.shape)
        pred = detect_people(processed, background, image_roi, CONFIG)

        tp, fp, fn, pairs = match_points(gt, pred, args.radius)
        total_tp, total_fp, total_fn = total_tp + tp, total_fp + fp, total_fn + fn
        squared_errors.append((len(gt) - len(pred)) ** 2)
        _, _, acc = person_metrics(tp, fp, fn)

        rows.append([name, len(gt), len(pred), len(gt) - len(pred), tp, fp, fn, f"{acc:.3f}"])
        print(f"{name}: real={len(gt)} detectado={len(pred)} TP={tp} FP={fp} FN={fn} acc={acc:.3f}")

        draw_debug(image, gt, pred, pairs,
                   os.path.join(args.output, f"debug_{os.path.splitext(name)[0]}.png"))

    mse = float(np.mean(squared_errors))
    precision, recall, accuracy = person_metrics(total_tp, total_fp, total_fn)

    with open(os.path.join(args.output, "results.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["image", "gt_count", "pred_count", "error", "tp", "fp", "fn", "accuracy"])
        writer.writerows(rows)

    print("\n=== Resumen ===")
    print(f"Imágenes:            {len(images)}")
    print(f"MSE (conteo):        {mse:.3f}")
    print(f"RMSE (conteo):       {np.sqrt(mse):.3f}")
    print(f"Precisión (persona): {precision:.3f}")
    print(f"Recall (persona):    {recall:.3f}")
    print(f"Accuracy (persona):  {accuracy:.3f}   (TP / (TP + FP + FN), radio={args.radius}px)")
    print(f"Resultados en:       {os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()
