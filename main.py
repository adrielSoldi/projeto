# main.py

import sys
import os

#garante que o python encontre os modulos do projeto
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from controllers.controller import AppController
from views.view import AppView
from models.model import ImageModel

def main():
    model = ImageModel()
    view = AppView()
    controller = AppController(model, view)
    view.mainloop()

if __name__ == "__main__":
    main()
