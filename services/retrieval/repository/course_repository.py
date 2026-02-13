import pandas as pd




class CourseRepository:
    def __init__(self, csv_path: str):
        self.df = pd.read_csv(csv_path, low_memory=False)
        self._normalize_columns()
        self._fill_missing()

    def _normalize_columns(self):
        self.df.columns = self.df.columns.str.strip().str.lower().str.replace(" ", "_")

    def _fill_missing(self):
        self.df = self.df.fillna("Not Provided")

    def build_documents(self):
        """Build text documents for RAG."""
        docs = []
        for _, row in self.df.iterrows():
            text = f"""
            Course Name: {row['course_name']}
            Duration: {row['duration']}
            Fees: {row['course_fees']}
            Fee Currency: {row['currency_type']}
            Country: {row['country_name']}
            Intake Type: {row['intake_type']}
            University Name: {row['university']}
            Next Intatakes: {row['intake_normalized']}
            Course Level: {row['level_name']}

            """.strip()

            docs.append({
                "id": row["id"],
                "intake_list": row['intake_list'],
                "text": text,
                "university": row['university'],
                "university_priority": row['priority'],
                "course_fees": row['course_fees'],
                "currency_type": row['currency_type'],
                "intake_type": row['intake_type'],
                "is_rolling_intake": row['is_rolling_intake'],
                "priority": row['priority'],
                "country_name": row['country_name'],
                "level_name": row['level_name'],
                "course_level": row['level']
            })
        return docs
     
    def get_row_by_id(self, doc_id):
        df = self.df[self.df["id"] == doc_id]

        if df.empty:
            return None

        return df.iloc[0]


