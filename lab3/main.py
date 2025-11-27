import sys
from LAB1.scanner import Scanner
from LAB2.parser import Mparser
from LAB3 import TreePrinter

if __name__ == '__main__':

    filename = sys.argv[1] if len(sys.argv) > 1 else "LAB3/data/example.txt"
    with open(filename, "r") as file:
        text = file.read()


    lexer = Scanner()
    parser = Mparser()

    ast = parser.parse(lexer.tokenize(text))
    
    # Zapis do pliku
    with open("tree_output.txt", "w") as f:
        # Przekierowujemy standardowe wyjście (stdout) do pliku
        original_stdout = sys.stdout
        sys.stdout = f
        
        # Ponieważ ast to lista instrukcji (zwrócona przez program), musimy po niej przeiterować
        try:
            for node in ast:
                node.printTree()
        except Exception as e:
            print(f"Error printing tree: {e}")
        
        # Przywracamy stdout
        sys.stdout = original_stdout

    print("Drzewo zostało zapisane do pliku tree_output.txt")
