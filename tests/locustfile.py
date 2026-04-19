from locust import HttpUser, task

class MyUser(HttpUser):

    @task
    def test_predict(self):
        self.client.post("/v1/predict", json={
            "feature1": 2,
            "feature2": 3
        })