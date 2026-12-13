from PySide6.QtWidgets import QApplication, QTreeWidget, QTreeWidgetItem, QMainWindow, QVBoxLayout, QWidget
from PySide6.QtGui import QIcon, QColor
from PySide6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self,table,headers):
        super().__init__()
        self.setWindowTitle("QTreeWidget Example")
        self.setGeometry(100, 100, 600, 400)

        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabels(headers)
        for s in table:
            self.tree_widget.addTopLevelItem(QTreeWidgetItem(s))

        # إضافة عناصر
        # top_item = QTreeWidgetItem(["الطلاب"])
        # child_item = QTreeWidgetItem(["Child Item", "Child Data"])
        # top_item.addChild(child_item)
        # self.tree_widget.addTopLevelItem(top_item)

        # # تخصيص العناصر
        # item = QTreeWidgetItem(["Item with Icon", "Details"])
        # item.setIcon(0, QIcon("new.ico"))
        # item.setBackground(0, QColor("black"))
        # item.setForeground(0, QColor("black"))
        # self.tree_widget.addTopLevelItem(item)

        # إعداد الأحداث
        self.tree_widget.itemClicked.connect(self.on_item_clicked)

        layout = QVBoxLayout()
        layout.addWidget(self.tree_widget)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)
         # إضافة حدود للشجرة
         # تخصيص الحدود لكل العناصر
        self.tree_widget.setStyleSheet("""
            QTreeWidget {
                border: 1px solid black; /* حدود الشجرة */
            }
            QHeaderView::section{
                border: 1px solid black; /* حدود رؤوس الأعمدة */
            }
            QTreeWidget::item {
                border: 1px solid black; /* حدود العناصر الفردية */
                padding: 2px;
                
            }
            QTreeWidget::item:selected {
                background-color: lightgreen; /* تغيير لون الخلفية عند تحديد العنصر */
            }
        """)

    def on_item_clicked(self, item, column):
        print(f"Clicked on item: {item.text(column)}")

# if __name__ == "__main__":
#     app = QApplication()
#     window = MainWindow()
#     window.show()
#     app.exec()
