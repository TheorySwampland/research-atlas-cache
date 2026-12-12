# 三站根窗与任意站探测

本端 `ising-c4-01`，Lacia。有限零场铁磁图，正键支撑连通且耦合有限。以下证明[排名法向稿 (1)](../rank/normal.md) 在根窗 $w\ge0$ 支持于至多三站时成立。**探测 $v$ 可读全图**，与两表共同只读三站的星图实现分开。根的排名任意。使用[首根凸性](../../20261211-ising-c4-09/angle.md#四个等价条件)、GKS 和零场 Lebowitz 四点界。下文均为候选推导。

## 记号和两站

记 $G_{ij}=E\sigma_i\sigma_j$，$G_i$ 为相应整行，$M(w)=E\cos(\sigma\cdot w)$，$F$ 为非负窗的首根倒数。实根的正法向 $n$ 只差正倍数。要证
$$
                 n\cdot v\le n\cdot w
            \qquad(v\ge0,\ F(v)=1).                               \tag{1}
$$
凡 $w$ 自身是首根，(1) 由凸性成立。特别单站首根 $(\pi/2)e_i$ 给
$$
                             G_i\cdot v\le\pi/2.                  \tag{2}
$$
增减单坐标的 $\pi$ 整数倍以及整张表翻号都不改变正法向。故以 $[0,\pi)$ 中的代表作 $w$ 即可。两站时有
$$
           M(a,b)=\cos a\cos b-G_{12}\sin a\sin b .
$$
根的两角如均在 $(0,\pi/2)$，便是首根。如均在 $(\pi/2,\pi)$，反射成 $(\pi-a,\pi-b)$ 是不增各坐标的首根。余下只有单站情形。

## 三站分解

设三站编号 $1,2,3$。先避开每个坐标为 $0,\pi/2$ 的情形。三角均小于 $\pi/2$ 时，
$$
           M(w)=\prod_i\cos w_i\,
               \big(1-\sum_{i<j} G_{ij}\tan w_i\tan w_j\big)
$$
说明它是首根。三角均大于 $\pi/2$ 时同时反射即可。余下重排后只有两类
$$
       w=(a,b,\pi-c)\qquad\text{或}\qquad
       w=(\pi-a,\pi-b,c),\qquad a,b,c\in(0,\pi/2).
$$
它们的正法向与 $(a,b,-c)$ 相同。写
$$
 \begin{gathered}
      x=\tan a,\quad y=\tan b,\quad z=\tan c,\qquad
      g=G_{12},\quad u=G_{13},\quad r=G_{23},\\
      D=u x+r y,\qquad T=\sqrt{gxy}.
 \end{gathered}
$$
根方程为
$$
                       T^2=1+zD .                                  \tag{3}
$$
由正弦展开，对全图任意站 $l$ 可取
$$
        n_l=xG_{1l}+yG_{2l}-zG_{3l}
                  +xyz E[\sigma_l\sigma_1\sigma_2\sigma_3].
$$
确实这是 $(a,b,-c)$ 的负梯度除以三枚余弦之积，第 3 项分量为正，故全表取向正确。令 $N=xG_1+yG_2$，则
$$
     n_1=N_1+z(xyr-u),\quad
     n_2=N_2+z(xyu-r),\quad n_3=D(1+z^2).                            \tag{4}
$$
零场 Lebowitz 不等式逐站给
$$
                      n\le N+xyz(rG_1+uG_2)+z(T^2-1)G_3 .           \tag{5}
$$
所用四点式 $E\sigma_l\sigma_1\sigma_2\sigma_3\le rG_{1l}+uG_{2l}+gG_{3l}$ 在标记重合时直接成立。标记互异时，也可将四源电流与无源电流相加，从 $l$ 至少通到另外一个标记，按这三个连通事件作并集上界，再各自用双流换源得到右边。

$N$ 正是两站首根 $(a',b',0)$ 的一枚法向，其中
$$
                   a'=\arctan(x/T),\qquad b'=\arctan(y/T).
$$
因此对任一全图首根 $v$，由 (2)、(3)、(5) 有
$$
          n\cdot v\le N_1a'+N_2b'
                    +\frac\pi2 zxy(u+r)+\frac\pi2 z^2D.             \tag{6}
$$
以下只须证明 $n\cdot w$ 下盖 (6) 右侧。

## 两站角差

记 $\delta_a=\pi/2-a$，$\delta_b=\pi/2-b$。先证两类都用到的
$$
          B=N_1(a-a')+N_2(b-b')\ge z(u a+r b).                     \tag{7}
$$
事实上 $N_1=x+g y,N_2=y+g x$，故
$$
          B=\int_1^T \left(\frac{x^2+T^2}{x^2+s^2}
                       +\frac{y^2+T^2}{y^2+s^2}\right)ds
                    \ge 2(T-1).
$$
另一方面由 GKS 有 $r\ge gu$ 及 $u\ge gr$，从而
$$
              \frac{D}{u+r}\ge\frac{2\sqrt{urxy}}{u+r}
                 \ge T .
$$
第二步因 $r/u\in[g,1/g]$，有 $2\sqrt{ur}/(u+r)\ge2\sqrt g/(1+g)\ge\sqrt g$。由反正切的凹性及 $s\mapsto(\arctan s)/s$ 递减，
$$
    \frac{u a+r b}{D}\le\frac{\arctan T}{T}\le\frac{2}{T+1}.
$$
末步因 $2T/(1+T)-\arctan T$ 在 $T\ge1$ 非减且初值正。结合 (3) 即得 (7)。

## 第一类

若 $w=(a,b,\pi-c)$，由 (4)、(7) 得 $n\cdot w$ 减去 (6) 右侧至少为
$$
         D\left((1+z^2)(\pi-c)-\tfrac\pi2 z^2\right)
                         -zxy(r\delta_a+u\delta_b).
$$
对 $s>0$ 有
$$
                   \frac{s}{1+s^2}\le\arctan(1/s)\le1/s .         \tag{8}
$$
所以括号至少为 $\pi/2+z$，而 $xy(r\delta_a+u\delta_b)\le D$。得 (1)。

## 第二类

若 $w=(\pi-a,\pi-b,c)$，置 $X=zxu,Y=zyr$，故 $X+Y=T^2-1$。由 (4)、(7) 得 $n\cdot w$ 减去 (6) 右侧至少为
$$
   2(N_1-zu)\delta_a+2(N_2-zr)\delta_b
        +zxy(r\delta_a+u\delta_b)
        +D\left((1+z^2)c-\tfrac\pi2 z^2\right).                    \tag{9}
$$
末项至少为 $-zD=-X-Y$，由 $z^2\arctan(1/z)\le z$。另一方面
$$
       N_1-zu=x+\frac{1+Y}{x},\qquad
       N_2-zr=y+\frac{1+X}{y}.
$$
故 (9) 前三项至少为
$$
       Y(2/x+x)\delta_a+X(2/y+y)\delta_b\ge Y+X ,
$$
最后一步用 (8)。这完成第二类。

若三站中有一角恰为 $\pi/2$，其余两角均非零，可在三站的实零面内逼近，保持三角均在 $(0,\pi)$。正法向各分量严格正，故两维局部零面上没有坐标函数局部恒定，避开三张指定坐标面即可。法向连续，(1) 传到极限。原支持不足三站已经单独处理。

## 范围

三站外的任意多站均可承载探测 $v$，也可作为隐藏站。上文对三站根窗使用非负性，两类折叠只用于识别法向，右边的 $n\cdot w$ 仍须保留原来的非负角，未证明可逐坐标改成离 $\pi\mathbb Z$ 的距离。根窗支撑超过三站的一般结论仍待证，另一个特殊族见下节。

## 任意多个直角

另有一个不限制根窗支持数的特殊族。设 $A$ 为奇数个站，$w_i=\pi/2$ 于 $A$，其余为零。则 $M(w)=0$，正法向为
$$
              n_l=E[\sigma_l\sigma_A],\qquad
                  \sigma_A=\prod_{j\in A}\sigma_j.
$$
对任一 $l\notin A$，将源集为 $A\cup\{l\}$ 的电流和无源电流叠加。由于每个分量内总源数为偶，$l$ 至少连到一枚 $A$ 中标记。每一事件 $l\leftrightarrow j$ 通过换源把质量改写为 $G_{lj} E\sigma_{A\setminus\{j\}}$。因此
$$
                  n_l\le\sum_{j\in A}G_{lj}n_j .                  \tag{10}
$$
$l\in A$ 只看右侧 $j=l$ 一项即可。当 $|A|\ge3$ 时，每个 $l$ 处均有严格不等。对外站取一组具有指定源的整数电流并额外加入双份生成树即可得到多个事件同时发生的严格正质量。对内站右侧还有其它正项。

由 (2) 对任意首根 $v$ 有 $n\cdot v\le(\pi/2)\sum_{j\in A}n_j=n\cdot w$。至少三个直角时严格。逐坐标加任意非负整数倍 $\pi$ 不改变法向，也保留此结论。原直角表在有号版本中可各自变号。由于固定图的非负首根点集紧，严格情形还有一个根面内的相对开邻域使 (1) 仍成立。这里的邻域未控制随图的变化。

## 直角表再添两站

令 $A$ 非空，$w$ 在 $A$ 上为 $\pi/2$，另在两个不同外站 $i,j$ 有严格介于 $0,\pi$ 且不等于 $\pi/2$ 的角，其余为零。对奇集 $S$ 记 $N^S_l=E\sigma_l\sigma_S$。对偶集 $B$ 记 $K_B=E\sigma_B>0$。下标 $Si,Sij$ 表并入相应站。由 (10)，每枚非负首根 $v$ 均满足
$$
             N^S\cdot v\le\frac\pi2\sum_{l\in S}N^S_l .           \tag{11}
$$

**$A$ 为奇集。** 无条件有 (1)。两枚新角的正切必须异号，由余弦展开可知。交换后可取为 $a,\pi-c$，其中 $0<a,c<\pi/2$。令 $x=\tan a,z=\tan c$，$U=K_{Ai},V=K_{Aj}$。根方程和一枚正法向分别为
$$
         xU=zV,\qquad n=N^A+xz N^{Aij}.
$$
因此 $n_i=U+xz V$，$n_j=V+xz U$。由 (11) 给出
$$
 \begin{aligned}
 n\cdot w-n\cdot v
     &\ge a U+(\pi-c)V+xz\big[(a-\pi/2)V+(\pi/2-c)U\big]\\
     &\ge V\big[(\pi-c)-z+z^2\arctan(1/z)\big]>0 .
 \end{aligned}
$$
最后用 (8) 及 $z/(1+z^2)\le1/2$。

**$A$ 为偶集。** 两枚新角正切同号，两角均钝时整体反射化为均锐，直角不变。仍令 $x=\tan a,y=\tan b$ 表锐角的正切。此时
$$
         xy=K_A/K_{Aij},\qquad n=x N^{Ai}+y N^{Aj}.
$$
若 $K_{Aij}\ge K_A$，有 (1)。因为 $n_i=xK_A+y K_{Aij}$，$n_j=yK_A+x K_{Aij}$。再用 (11)，得到
$$
           n\cdot w-n\cdot v
                    \ge K_A[R(x)+R(y)],\qquad
            R(t)=\frac{\arctan t}{t}-t\arctan(1/t).
$$
函数 $R$ 递减，因为 $R'(t)=1/t-(\arctan t)/t^2-\arctan(1/t)\le0$，用 (8) 即得。又有 $R(1/t)=-R(t)$，而 $xy\le1$。

若 $K_{Aij}=G_{ij}K_A$ 也有 (1)。确实此时 $xG_i+yG_j$ 是两站首根 $(a,b)$ 的法向。将 (10) 分别用于 $Ai,Aj$，把 $i,j$ 两行留在一起，得到
$$
            n\le K_A(xG_i+yG_j)+\sum_{l\in A}n_l G_l .
$$
与 $v$ 配对后第一项至多 $K_A[(x+G_{ij} y)a+(y+G_{ij} x)b]=n_i a+n_j b$，其余每项用 (2) 即得。以上两个偶集判据不覆盖 $G_{ij}K_A<K_{Aij}<K_A$ 的一般情形。
