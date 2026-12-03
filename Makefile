SRC_DIR := src
TARGET  := balda

.PHONY: all pdf readme clean

all: pdf readme

pdf: $(TARGET).pdf

readme: README.md

README.md: $(SRC_DIR)/$(TARGET).tex $(SRC_DIR)/references.bib scripts/tex2md.py
	python3 scripts/tex2md.py

$(TARGET).pdf: $(SRC_DIR)/$(TARGET).tex $(SRC_DIR)/references.bib
	cd $(SRC_DIR) && xelatex -interaction=nonstopmode -halt-on-error $(TARGET).tex
	cd $(SRC_DIR) && bibtex $(TARGET)
	cd $(SRC_DIR) && xelatex -interaction=nonstopmode -halt-on-error $(TARGET).tex
	cd $(SRC_DIR) && xelatex -interaction=nonstopmode -halt-on-error $(TARGET).tex
	cp $(SRC_DIR)/$(TARGET).pdf $(TARGET).pdf

clean:
	rm -f $(SRC_DIR)/*.aux $(SRC_DIR)/*.bbl $(SRC_DIR)/*.bcf $(SRC_DIR)/*.blg \
	      $(SRC_DIR)/*-blx.bib $(SRC_DIR)/*.log $(SRC_DIR)/*.out $(SRC_DIR)/*.run.xml \
	      $(SRC_DIR)/*.fdb_latexmk $(SRC_DIR)/*.fls $(SRC_DIR)/*.synctex.gz \
	      $(SRC_DIR)/$(TARGET).pdf
