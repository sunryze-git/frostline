// Renders a fixed set of Qt widgets with the active style and saves the window to a PNG, so style work is verified by pixels.
// usage: gallery OUT.png   (pick the style with -style NAME)
#include <QApplication>
#include <QWidget>
#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QPushButton>
#include <QToolButton>
#include <QLineEdit>
#include <QComboBox>
#include <QSpinBox>
#include <QCheckBox>
#include <QRadioButton>
#include <QSlider>
#include <QProgressBar>
#include <QTabWidget>
#include <QListWidget>
#include <QGroupBox>
#include <QMenuBar>
#include <QMenu>
#include <QScrollBar>
#include <QLabel>
#include <QTimer>
#include <QPixmap>
#include <QTreeWidget>
#include <QTextEdit>
#include <QToolBar>
#include <QMainWindow>
#include <QStatusBar>
#include <QTabBar>
#include <QHeaderView>
#include <QStyle>
#include <QStyleOptionMenuItem>
#include <cstdio>

int main(int argc, char** argv) {
    QApplication app(argc, argv);
    QString out = argc > 1 ? QString::fromLocal8Bit(argv[argc - 1]) : "gallery.png";
    QMainWindow w;
    w.resize(760, 640);
    auto* mb = w.menuBar();
    auto* fm = mb->addMenu("File"); fm->addAction("Open"); fm->addAction("Save"); fm->addSeparator(); fm->addAction("Quit");
    mb->addMenu("Edit");
    mb->addMenu("View");
    auto* tb = w.addToolBar("tb");
    tb->addAction("New"); tb->addAction("Open"); tb->addSeparator(); tb->addAction("Save");
    auto* c = new QWidget; auto* v = new QVBoxLayout(c);
    auto* r1 = new QHBoxLayout;
    auto* b1 = new QPushButton("Normal"); auto* b2 = new QPushButton("Default"); b2->setDefault(true);
    auto* b3 = new QPushButton("Disabled"); b3->setEnabled(false);
    auto* b4 = new QPushButton("Checked"); b4->setCheckable(true); b4->setChecked(true);
    auto* tbn = new QToolButton; tbn->setText("Tool");
    r1->addWidget(b1); r1->addWidget(b2); r1->addWidget(b3); r1->addWidget(b4); r1->addWidget(tbn); r1->addStretch();
    v->addLayout(r1);
    auto* r2 = new QHBoxLayout;
    auto* le = new QLineEdit; le->setPlaceholderText("Input");
    auto* le2 = new QLineEdit("Typed text");
    auto* cb = new QComboBox; cb->addItems({"One", "Two"});
    auto* sp = new QSpinBox;
    r2->addWidget(le); r2->addWidget(le2); r2->addWidget(cb); r2->addWidget(sp);
    v->addLayout(r2);
    auto* r3 = new QHBoxLayout;
    auto* ck = new QCheckBox("Check"); ck->setChecked(true);
    auto* ck2 = new QCheckBox("Unchecked");
    auto* rb = new QRadioButton("Radio"); rb->setChecked(true);
    auto* rb2 = new QRadioButton("Radio off");
    r3->addWidget(ck); r3->addWidget(ck2); r3->addWidget(rb); r3->addWidget(rb2); r3->addStretch();
    v->addLayout(r3);
    auto* sl = new QSlider(Qt::Horizontal); sl->setValue(40);
    auto* pb = new QProgressBar; pb->setValue(60);
    v->addWidget(sl); v->addWidget(pb);
    auto* tabs = new QTabWidget;
    auto* lw = new QListWidget; for (int i = 0; i < 5; ++i) lw->addItem(QString("List item %1").arg(i)); lw->setCurrentRow(1);
    auto* tw = new QTreeWidget; tw->setHeaderLabels({"Name", "Size"});
    for (int i = 0; i < 3; ++i) { auto* it = new QTreeWidgetItem({QString("Folder %1").arg(i), "12 KB"}); it->addChild(new QTreeWidgetItem({"child", "1 KB"})); tw->addTopLevelItem(it); }
    tw->expandAll(); tw->setCurrentItem(tw->topLevelItem(1));
    auto* te = new QTextEdit; te->setPlainText("Plain text editor.\nSecond line with selection.");
    auto* gb = new QGroupBox("Group"); auto* gl = new QVBoxLayout(gb); gl->addWidget(new QLabel("Label inside group")); gl->addWidget(new QPushButton("Button in group"));
    tabs->addTab(lw, "List"); tabs->addTab(tw, "Tree"); tabs->addTab(te, "Text"); tabs->addTab(gb, "Group");
    v->addWidget(tabs, 1);
    w.setCentralWidget(c);
    w.statusBar()->showMessage("Status bar");
    w.setWindowTitle("Frostline gallery");
    auto sz = [&](const char* n, QWidget* x) { QSize h = x->sizeHint(); printf("METRIC %-14s %dx%d\n", n, h.width(), h.height()); };
    sz("button", b1); sz("toolbutton", tbn); sz("lineedit", le); sz("combobox", cb); sz("spinbox", sp);
    sz("checkbox", ck); sz("radio", rb); sz("progressbar", pb); sz("slider", sl);
    printf("METRIC %-14s %d\n", "tab-h", tabs->tabBar()->sizeHint().height());
    printf("METRIC %-14s %d\n", "list-row-h", lw->sizeHintForRow(0));
    printf("METRIC %-14s %d\n", "tree-row-h", tw->sizeHintForRow(0) > 0 ? tw->sizeHintForRow(0) : tw->visualItemRect(tw->topLevelItem(0)).height());
    printf("METRIC %-14s %d\n", "header-h", tw->header()->sizeHint().height());
    printf("METRIC %-14s %d\n", "menubar-h", mb->sizeHint().height());
    printf("METRIC %-14s %d\n", "toolbar-h", tb->sizeHint().height());
    printf("METRIC %-14s %d\n", "scrollbar-ext", app.style()->pixelMetric(QStyle::PM_ScrollBarExtent));
    printf("METRIC %-14s %d\n", "font-px", QFontMetrics(app.font()).height());
    printf("METRIC %-14s %s %.1f\n", "font", qPrintable(app.font().family()), app.font().pointSizeF());
    printf("METRIC %-14s %d\n", "frame-margin", app.style()->pixelMetric(QStyle::PM_DefaultFrameWidth));
    printf("METRIC %-14s %d\n", "layout-margin", app.style()->pixelMetric(QStyle::PM_LayoutLeftMargin));
    printf("METRIC %-14s %d\n", "layout-spacing", app.style()->pixelMetric(QStyle::PM_LayoutHorizontalSpacing));
    fm->popup(QPoint(0,0)); { QSize ms = fm->sizeHint(); printf("METRIC %-14s %dx%d actions=%d\n", "menu", ms.width(), ms.height(), (int)fm->actions().size()); fm->hide(); }
    fflush(stdout);
    w.show();
    if (qEnvironmentVariableIsSet("GALLERY_HOLD")) return app.exec();
    QTimer::singleShot(1200, [&] {
        w.grab().save(out);
        // second shot: open the File menu
        fm->popup(w.mapToGlobal(QPoint(10, 24)));
        QTimer::singleShot(600, [&] {
            fm->grab().save(out + ".menu.png");
            app.quit();
        });
    });
    return app.exec();
}
