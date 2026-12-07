import sys
import matplotlib.pyplot as plt
import seaborn as sns

def read_file(file_path):
    with open(file_path, 'r') as file:
        content = file.read()
    return content.splitlines()

def display(true_positive, true_negative, false_positive, false_negative):
    cm = [[true_positive, false_negative],
          [false_positive, true_negative]]
    plt.figure(figsize=(8, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Greens')
    plt.title('Confusion Matrix')
    plt.ylabel('True label')
    plt.xlabel('Predicted label')
    plt.show()

def print_report(jedi, sith, accuracy, total):
    """
    jedi / sith : tuple (precision, recall, f1, total_de_la_classe)
    accuracy    : float
    total       : nombre total d'exemples
    """
    print(f"{'':10}{'precision':>10}{'recall':>10}{'f1-score':>10}{'total':>10}")
    print()
    for name, (precision, recall, f1, count) in (("Jedi", jedi), ("Sith", sith)):
        print(f"{name:10}{precision:>10.2f}{recall:>10.2f}{f1:>10.2f}{count:>10}")
    print()
    print(f"{'accuracy':10}{'':>10}{'':>10}{accuracy:>10.2f}{total:>10}")


def confusion_matrix(truth, prediction):
    try:
        if len(truth) != len(prediction):
            raise ValueError("Truth and prediction arrays must have the same length.")

        true_positive = 0
        true_negative = 0
        false_positive = 0
        false_negative = 0

        for t, p in zip(truth, prediction):
            if t == 'Jedi' and p == 'Jedi':
                true_positive += 1
            elif t == 'Sith' and p == 'Sith':
                true_negative += 1
            elif t == 'Sith' and p == 'Jedi':
                false_positive += 1
            elif t == 'Jedi' and p == 'Sith':
                false_negative += 1

        Accuracy = (true_positive + true_negative) / len(truth)
        recall = true_positive / (true_positive + false_negative) if (true_positive + false_negative) > 0 else 0
        precision = true_positive / (true_positive + false_positive) if (true_positive + false_positive) > 0 else 0
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        # Sith = the positive class here: "predicted Sith" = TN + FN, "really Sith" = TN + FP
        sith_precision = true_negative / (true_negative + false_negative) if (true_negative + false_negative) > 0 else 0
        sith_recall = true_negative / (true_negative + false_positive) if (true_negative + false_positive) > 0 else 0
        sith_f1 = 2 * (sith_precision * sith_recall) / (sith_precision + sith_recall) if (sith_precision + sith_recall) > 0 else 0
        
        print_report(
        (precision, recall, f1_score, true_positive + false_negative),               # Jedi
        (sith_precision, sith_recall, sith_f1, true_negative + false_positive),      # Sith
        Accuracy,
        len(truth),
        )

        print(f"\n[[{true_positive} {false_negative}]\n [{false_positive} {true_negative}]]")
        display(true_positive, true_negative, false_positive, false_negative)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    except KeyboardInterrupt as e:
        print(f"\rInterrupted {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python Confusion_Matrix.py <prediction_file> <truth_file>")
        sys.exit(1)
    truth_file = read_file(sys.argv[2])
    prediction_file = read_file(sys.argv[1])
    confusion_matrix(truth_file, prediction_file)
