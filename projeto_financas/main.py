from model import FinanceModel
from view import FinanceView
from controller import FinanceController

if __name__ == "__main__":
    model = FinanceModel()
    view = FinanceView()
    controller = FinanceController(model, view)

    view.mainloop()
    