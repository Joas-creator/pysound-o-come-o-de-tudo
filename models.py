from typing import Self

from flask_sqlalchemy import SQLALchemy
from datetime import datetime

db = SQLALchemy()

# Tabela de associação: muitos para muitos entre playlist e sons 
playlist_songs = db.Table('palylist_song',
                        db.Column('playlist_id', db.Integer, db.Foreignkey('playlist.id')),
                        db.Column('song_id', db.Interger, db.ForeignKey('song.id'))
                        )
class User(db.model)
    id = db.Column(db.Interger, primary_key=True)
    userName = db.Column(db.String(50), unique=True, nullable=False)
    email= db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.string(200), nullable=False)
    created_at = db.colum(db.DateTime, default=datetime.utcnow)

    #relacionamento
    songs = db.relationship('Song', backref='owner', lazy=True)
    playlist = db.relationship('Playlist', backref='owner', lazy=True) 

    def to_dict(self):
        return{
         "id": self.id, "title": self.title, "artist": self.artist,
         "album": self.album, "duration": Self.duration,
         "genre": self.genre, "url": self.url,
         "added_by": self.owner.username
        }