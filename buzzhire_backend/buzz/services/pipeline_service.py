from django.db import connection

def get_pipeline_counts(job_id):
    query = """
    SELECT ps.name AS stage_name, COUNT(cpp.id) AS total
    FROM pipeline_stage ps
    LEFT JOIN candidate_pipeline_progress cpp 
        ON cpp.stage_id = ps.id
    WHERE ps.pipeline_id = (
        SELECT id FROM pipeline WHERE job_id = %s
    )
    GROUP BY ps.id
    ORDER BY ps.order;
    """
    with connection.cursor() as cursor:
        cursor.execute(query, [job_id])
        result = cursor.fetchall()
    return result
