from pydantic import BaseModel, ConfigDict, HttpUrl


class long_url_request(BaseModel):
    long_url: HttpUrl


class long_url_response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    long_url: str
    short_code: str
    short_url: str