"""
progress_tracker -- writes/reads job page-processing progress in Redis, so
GET /jobs/{id} can report progress without querying Postgres on every poll.
Placeholder -- implemented in the background worker phase.
"""

# TODO: implement set_progress(job_id, pages_done, total_pages) and
# get_progress(job_id) backed by Settings.REDIS_URL.
