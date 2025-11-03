# core/excel_worker.py
from PyQt5.QtCore import QThread, pyqtSignal
import traceback
from core.excel_utils import consolidate_excel_data_and_insert_chart

class ExcelWorker(QThread):
    log_signal = pyqtSignal(str, bool)  # message, is_error
    finished_signal = pyqtSignal(bool, str) # success, message

    def __init__(self, doc1_path, doc2_path, doc3_path, doc4_path, target_report_path,
                 append_mode_doc1=False, append_mode_doc2=False, append_mode_doc3=False):
        super().__init__()
        self.doc1_path = doc1_path
        self.doc2_path = doc2_path
        self.doc3_path = doc3_path
        self.doc4_path = doc4_path
        self.target_report_path = target_report_path
        self.append_mode_doc1 = append_mode_doc1
        self.append_mode_doc2 = append_mode_doc2
        self.append_mode_doc3 = append_mode_doc3

    def run(self):
        try:
            self.log_signal.emit("开始 Excel 数据汇总及图片插入...", False)
            # 预处理：当开启追加模式时，支持在同一输入中使用分号分隔的多个文件
            def normalize_paths(path_or_paths, allow_multi):
                if not path_or_paths:
                    return path_or_paths
                if allow_multi and isinstance(path_or_paths, str) and (';' in path_or_paths):
                    parts = [p.strip() for p in path_or_paths.split(';') if p.strip()]
                    return parts
                return path_or_paths

            doc1_paths = normalize_paths(self.doc1_path, self.append_mode_doc1)
            doc2_paths = normalize_paths(self.doc2_path, self.append_mode_doc2)
            doc3_paths = normalize_paths(self.doc3_path, self.append_mode_doc3)

            success = consolidate_excel_data_and_insert_chart(
                doc1_paths,
                doc2_paths,
                doc3_paths,
                self.doc4_path,
                self.target_report_path,
                append_mode_doc1=self.append_mode_doc1,
                append_mode_doc2=self.append_mode_doc2,
                append_mode_doc3=self.append_mode_doc3,
                log_callback=lambda msg, is_err=False: self.log_signal.emit(msg, is_err)
            )
            if success:
                self.finished_signal.emit(True, "数据汇总和图片插入成功！")
            else:
                self.finished_signal.emit(False, "数据汇总或图片插入失败，请查看日志。")
        except Exception as e:
            self.log_signal.emit(f"Excel 处理任务异常: {e}", True)
            self.log_signal.emit(traceback.format_exc(), True)
            self.finished_signal.emit(False, f"Excel 处理任务异常: {e}")
