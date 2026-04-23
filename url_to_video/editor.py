from moviepy import VideoFileClip
import os

class VideoEditor:
    def __init__(self, target_size=(256, 256), target_fps=30):
        self.target_size = target_size
        self.target_fps = target_fps

    def process_video(self, input_path, output_path):
        """
        Resizes the video to target_size and sets the target_fps.
        """
        if not os.path.exists(input_path):
            raise FileNotFoundError(f"Input video not found: {input_path}")

        clip = VideoFileClip(input_path)
        
        # Resize and set fps
        processed_clip = clip.resized(new_size=self.target_size).with_fps(self.target_fps)
        
        # Write to file
        processed_clip.write_videofile(
            output_path, 
            codec="libx264", 
            audio=False, 
            fps=self.target_fps,
            logger=None # Suppress moviepy output
        )
        
        clip.close()
        processed_clip.close()
        
        return output_path
