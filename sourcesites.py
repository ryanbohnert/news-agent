class SourceSites:
    def __init__(self, url, category, frequency, requested_by):
        self.url = url
        self.category = category
        self.frequency = frequency
        self.requested_by = requested_by

    def set_url(self, url):
        self.url = url

    def get_url(self):
        return self.url
    
    def set_category(self, category):
        self.category = category

    def get_category(self):
        return self.category

    def set_frequency(self, frequency):
        self.frequency = frequency

    def get_frequency(self):
        return self.frequency

    def set_requested_by(self, requested_by):
        self.requested_by = requested_by

    def get_requested_by(self):
        return self.requested_by

    def display_info(self):
        print(f"URL: {self.url}")
        print(f"Category: {self.category}")
        print(f"Frequency: {self.frequency}")
        print(f"Requested By: {self.requested_by}")