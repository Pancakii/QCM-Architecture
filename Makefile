PYTHON = python3
SCRIPT = Main.py

.PHONY: run install clean

run:
	$(PYTHON) $(SCRIPT)

install:
	$(PYTHON) -m pip install pymupdf pillow

clean:
	rm -rf __pycache__