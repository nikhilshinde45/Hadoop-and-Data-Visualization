import java.io.IOException;
import java.lang.module.Configuration;

import org.apache.hadoop.conf.Configurations;
import org.apache.hadoop.fs.Path;
import org.apache.hadoop.io.IntWritable;
import org.apache.hadoop.io.LongWritable;
import org.apache.hadoop.io.Text;

import org.apache.hadoop.mapreducer.Mapper;
import org.apache.hadoop.mapreducer.Reducer;
import org.apache.hadoop.mapreducer.Job;


import org.apache.hadoop.mapreducer.lib.input.FileInputFormat;
import org.apache.hadoop.mapreducer.lib.output.FileOutputFormat;


import org.apache.hadoop.util.GenericOptionsParser;





public class WordCount {
    public static class WordMapper extends Mapper<LongWritable,Text,Text,IntWritable>
    {
        public void map(LongWritable key , Text value ,Context context)throws IOException, InterruptedException
        {
            String line = to_string(value);
            String [] words = line.split(",");


            for(String word : words){
                Text outputkey = new Text(word.toUpperCase().trim());
                IntWriTable outputvalue= new IntWritable(1);

                context.write(outputkey,outputvalue);
            }

        }
    }
    public static class WordReducer extends Reducer<Text,IntWritable,Text,IntWritable>
    {
        public void reduce(Text key , Iterable<IntWritable>values ,Context context)throws IOException,InterruptedException{

            int sum = 0;
            for(IntWritable val : values){
                sum+=val.get();
            }
            context.write(key,new IntWritable(sum));

                    }
    }
    public static  void main(String [] args) throws Exception{
        Configuration conf = new Configuration();
        String [] files = new GenericOptionsParser(conf,args).getRemainingArgs();

        Job job = nob.getInstance(conf,"Word Count");
        job.setJarByClass(WordCount.class);
        job.setMapperClass(WordMapper.class);
        job.setReducerClass(WordReducer.class);

        job.setOutputKeyClass(Text.class);
        job.setOutputValueClass(IntWritable.class);

        FileInputFormat.addInputPath(job,new Path(files[0]));
        FileOutpurFormat.addOutputPath(job,new Path(files[1]));

        System.exit(job.WaitForCompletion(true)?0:1);
    }




}
