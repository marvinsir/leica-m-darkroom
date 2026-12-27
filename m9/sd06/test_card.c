#include "card.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
typedef struct {unsigned char data[M9L_READ_LIMIT];int size;} File;
static int read_card(void *v,const char *name,uint8_t *p,size_t n){
    File *f=v;
    assert(!strcmp(name,"M9LOOK.M9L") && n==M9L_READ_LIMIT);
    if(f->size>0)memcpy(p,f->data,(size_t)f->size);
    return f->size;
}
int main(int argc,char **argv){
    Card c={0};
    int tested=0,flips=0;
    for(int i=1;i<argc;i++){
        FILE *in=fopen(argv[i],"rb");assert(in);
        File f={{0},0};
        f.size=(int)fread(f.data,1,sizeof(f.data),in);
        assert(!ferror(in) && f.size==6152);
        fclose(in);
        if(strstr(argv[i],"SILVER.")){assert(mount_card(&c,read_card,&f)==OFF);continue;}
        assert(mount_card(&c,read_card,&f)==ON);
        Shot jobs[8]={{0}},disabled={0};
        assert(start_shot(&c,&disabled,0) && !disabled.table);
        for(int j=0;j<8;j++){assert(start_shot(&c,jobs+j,1));assert(jobs[j].table);}
        remove_card(&c);
        Shot future={0};
        assert(start_shot(&c,&future,1) && !future.table);
        for(int j=7;j>=0;j--){
            unsigned p=j%2?THUMB_PATH:JPEG_PATH;
            assert(finish_path(&c,jobs+j,p));
            assert(!finish_path(&c,jobs+j,p));
            assert(mount_card(&c,read_card,&f)==BUSY);
            assert(!memcmp(jobs[j].table,f.data+64,6084));
            assert(finish_path(&c,jobs+j,3-p));
            assert(c.users==(unsigned)j);
        }
        assert(mount_card(&c,read_card,&f)==OFF);
        memset(&c,0,sizeof c);
        for(int k=0;k<f.size;k++){
            f.data[k]^=1u;
            assert(mount_card(&c,read_card,&f)==OFF && !c.ready);
            f.data[k]^=1u;
            flips++;
        }
        for(int k=-1;k<=6153;k++)if(k!=6152){
            f.size=k;
            assert(mount_card(&c,read_card,&f)==OFF);
        }
        tested++;
    }
    assert(tested==7);
    printf("PASS %d profiles, %d corruptions, 56 held frames, invalid file lengths and I/O errors\n",tested,flips);
}
