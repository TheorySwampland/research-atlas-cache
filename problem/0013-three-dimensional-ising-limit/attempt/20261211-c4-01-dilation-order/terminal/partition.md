# 全图各键都可调仍不能只验硬接线

本端 `ising-c4-01`。有限图解析反例，候选。沿用[一枚无角边](interior.md)的记号。此处让两图的**每一站都带可调的非负角，所有站对都可独立增加共同铁磁键**。在这些自由度下，首根倒数之比的最坏值仍可严格超过所有删键、硬接线角点的最坏值。这里只排除一般有限图的一种归约。

## 结论

有两张五站完全图 $X,Y$，原键各自均严格正。对 $s\in[0,\infty]^{10}$，共同增加每对站的键强 $s_{ij}$，设
$$
     R(s)=\max\left\{\frac{F_{X+s}(v)}{F_{Y+s}(v)}
                     : v\ge0,\ \sum_i v_i=1\right\}.
$$
则
$$
             \boxed{\quad R(s_*)>
                     \max_{s\in\{0,\infty\}^{10}} R(s)>1,\quad}       \tag{1}
$$
其中 $s_*$ 只把 $34$ 的键强增加 $\frac12\log 2$。因右侧为有限表且有严格间隙，也可把左侧其它九条增量都改成足够小的正数。首根连续性见[管定理](../angle/tube.md)，共同加无穷键等于两图作同一并点。故右端只须检验所有站的分区。

## 四个可见标记

先让 $Y$ 有一个不读角的隐站 $\tau$。写
$$
       k_X=1/4,\qquad k_Y=3/4,\qquad
       l_X=l=1/8,\qquad l_Y=l+\epsilon ,
$$
其中 $\epsilon>0$ 充分小。用 $t=e^{-2s_{34}}\in[0,1]$。各图能量指数为
$$
 \begin{aligned}
   &J_Z\sigma_1\sigma_2+
            (-\tfrac12\log l_Z+s_{34})\sigma_3\sigma_4\\
   &\qquad + b_Z\tau(\sigma_1+\sigma_2)
       +\epsilon\big[a_Z(\sigma_1+\sigma_2)+M_Z\tau\big]
                                               (\sigma_3+\sigma_4).
 \end{aligned}                                                       \tag{2}
$$
取 $b_X=M_X=0,\ a_X=1$，即可略去 $X$ 的 $\tau$。固定 $0<b_Y$ 使 $\cosh(2b_Y)<4/3$，令 $p_Z=\tanh(2b_Z)$。取 $J_Z>0$ 使 $e^{-2J_Z}=k_Z\cosh(2b_Z)$。固定充分大的 $M_Y=M>0$，$a_Y>0$ 的选法见下节。先不允许 $34$ 以外的增键。

沿用[四站稿](interior.md)的 $A,B,C,D$，分别记第一、二对角的和与差。对任一图，省号后令
$$
 \begin{aligned}
    U&=\cosh(4\epsilon a)\cosh(2\epsilon M_Z)
            +p_Z\sinh(4\epsilon a)\sinh(2\epsilon M_Z),\\
    S&=\sinh(4\epsilon a)\cosh(2\epsilon M_Z)
            +p_Z\cosh(4\epsilon a)\sinh(2\epsilon M_Z),\\
    V&=\cosh(2\epsilon M_Z),\qquad L=U+l_Z t,\qquad
        k'=k_Z\frac{V+l_Z t}{U+l_Z t}.
 \end{aligned}
$$
对 $\tau$ 求和，再将 $\sigma_1,\sigma_2$ 同号与异号分开，虚源配分除正常数即为
$$
 \begin{aligned}
 P(v)={}&(\cos A+k'\cos B)
                  \left(\cos C+\frac{l_Zt}{L}(\cos D-\cos C)\right)\\
      &+(k_Z-k')\cos B\,\frac{l_Zt}{L}(\cos D-\cos C)
                            -\frac{S}{L}\sin A\sin C .              \tag{3}
 \end{aligned}
$$
确实两对同号时同向、反向的相对权为 $U\pm S$，第一对异号时取向项消失，只留下 $V$。写
$$
       \alpha(k)=\arccos(-k),\qquad
       \alpha_Z=\alpha(k_Z),\quad
       h_Z=\frac{k_Z}{\alpha_Z\sqrt{1-k_Z^2}}.
$$
$h_Z$ 是 $\log\alpha(k_Z)$ 对 $\log k_Z$ 的导数。

## 调参及单边最大值

选择唯一的 $a_Y=a_Y(\epsilon)>0$ 使
$$
       d_Z=a_Z^2+p_ZM_Z a_Z,\qquad
       \frac{h_Y d_Y}{h_X d_X}
           =\frac{l_X}{l_Y}
                \left(\frac{1+l_Y/2}{1+l_X/2}\right)^2 .            \tag{4}
$$
其中 $d_X=1$，所以 $a_Y$ 在零附近光滑且有严格正极限。由直接展开，
$$
 \begin{aligned}
       U-V&=8\epsilon^2 d_Z+O_M(\epsilon^4),\\
       S&=\epsilon(4a_Z+2p_ZM_Z)+O_M(\epsilon^3).
 \end{aligned}
$$

取 $M$ 充分大、再取 $\epsilon$ 充分小。对每个 $0\le t\le1$，四标全窗的最大值恰是
$$
               R_{34}(t)=\frac{\alpha(k'_Y)}{\alpha(k'_X)} .         \tag{5}
$$
证明完全可按[四站稿 (3)–(5)](interior.md)复用，下面核对变更点。

* (3) 的 $Y$ 首根仍给 $\cos A+k'_Y\cos B\ge0$，因为删去第二对的角后 $C=D=0$。删弱所有接到第二对的跨组键后 $C\le\alpha(l_Y t)\le\alpha_X$。第一对的凹函数余量原样成立。
* 极限 $\epsilon=0$ 中第二对的角乘 $\lambda_0=\alpha_X/\alpha_Y<4/5$ 后，其因子严格为正。因此任何竞争方向仍需 $A\to\alpha_Y,\ B\to0$，在 $\lambda v$ 处 $P_X\le0$，其中 $\lambda=\alpha(k'_X)/\alpha(k'_Y)$。
* 若 $C>0$，(3) 中 $Y$ 末项的负值至少为 $c\epsilon M C$，$c>0$ 只依赖 $p_Y,k_Y$，中间项绝对值为 $O_M(\epsilon^2 C)$。在 $X$ 中末项绝对值只为 $O(\epsilon C)$。故依旧有 $P_X(\lambda v)\ge c'\epsilon M C-O(\epsilon C)-O_M(\epsilon^2 C)>0$，矛盾。若 $C=0$，只能 $B=0$。这就得到 (5)。

由 $U-V$ 估计，令 $R_0=\alpha_Y/\alpha_X>1$，有
$$
 \begin{aligned}
       \log R_{34}(t)&=\log R_0+8\epsilon^2 B_\epsilon(t)
                                               +O_M(\epsilon^4),\\
       B_\epsilon(t)&=\frac{h_Xd_X}{1+l_Xt}
                                -\frac{h_Yd_Y}{1+l_Yt}.
 \end{aligned}
$$
误差一致。利用 (4)，
$$
   B_\epsilon'(t)=\frac{h_Xd_X l_X}{(1+l_X t)^2}
       \left[
           \left(\frac{(1+l_Y/2)(1+l_Xt)}
                       {(1+l_X/2)(1+l_Yt)}\right)^2-1
       \right].
$$
方括号中平方前的比值减一恰好为
$\epsilon(1/2-t)/[(1+l_X/2)(1+l_Yt)]$。故中点比两端各高至少 $c\epsilon$，$c>0$ 不依赖 $\epsilon$。于是
$$
            R_{34}(1/2)>\max\{R_{34}(0),R_{34}(1)\}>1 .             \tag{6}
$$
这里令 $l_X,l_Y$ 的差随 $\epsilon$ 缩小，是为了控制其它硬接线。

## 四标的其它硬接线

考察任一标记分区，在每组内硬并为一站，不再加其它键。原角在每组内求和，遍历组上所有非负窗即可。$t=1$ 对应未增加 $34$，分区并了 $34$ 时等效为 $t=0$。

* 全不合并、只并 $34$ 的两项已由 (6) 处理。
* 若 $1,2$ 在同组，$\epsilon=0$ 时两图在各组上的自旋律相同，首根比均为一。有限标记首根在角单纯形上一致连续，故不足以竞争。
* 若 $1,2$ 在不同组，而 $3,4$ 分别并到这两组，$\epsilon=0$ 的有效两站参数为 $k_Z l$。最大比为 $\alpha(k_Y l)/\alpha(k_X l)<R_0$。两站最优性见[四站稿 (3)](interior.md)，严格号可直接用 $\alpha(k_Yl)\le\alpha_X<3\pi/5$，$\alpha(k_Xl)\ge\pi/2$ 与 $R_0>5/4$。

还剩两类，由两对内部的置换对称，只须处理只并 $13$ 和只并 $134$。

**只并 $13$。** 写 $o=13$ 为合并点。$\epsilon=0$ 时 $o,2$ 是第一对，$4$ 是只接到 $o$ 的叶，两图共享叶相关系数 $g=(1-l)/(1+l)\in(0,1)$。在 $0\le w\le\pi/2$ 读叶的角，消去叶等于在 $o$ 加
$$
                  \phi_g(w)=\arctan(g\tan w),
                      \qquad\phi_g(\pi/2)=\pi/2 .
$$
省掉的模因子严格正，$\phi_g$ 严格凸，因为 $\phi_g'(w)=g/(\cos^2w+g^2\sin^2w)$ 严格增。将 $Y$ 角定在首根，则 $o$ 的合计角和 $2$ 的角正好在两站首根。确实消去叶后沿射线的两角非减，从零到此根不会越过较早的首根。将原角乘 $\lambda_0$ 后，若 $w>0$，$o$ 所加的叶角严格小于 $\lambda_0\phi_g(w)$。由两站比较和正角严格序，$X$ 此时严格在首根前。因此 $\epsilon=0$ 的唯一最优方向是 $w=0$、$o,2$ 角相等，最大比为 $R_0$。

$\epsilon=0$ 的两图在合并后正键连通，光滑参数变化时单根给首根比在角单纯形各点附近的光滑性，沿 $\epsilon$ 的一阶展开余项对角一致。故最大值的一阶右导数等于上述唯一最优方向的偏导数。直接证明可对每个 $\epsilon$ 取一个最优窗，由紧性其聚点必在零参数最优方向，再用一致一阶展开从上估计，固定最优方向从下估计。

在 $4$ 的角为零时，求和后 $o,2$ 的有效参数为
$$
                 \widehat k_Z
                 = k_Z\frac{V+l_Z}{U+S+l_Z}.
$$
同号的第一对强制 $\sigma_3=\sigma_1$，对 $\sigma_4=\pm\sigma_3$ 分别读到 $U+S,l_Z$，异号时为 $V,l_Z$。故这个最优值的对数在零处的右导数为
$$
      \frac{4h_X-h_Y(4a_Y(0)+2p_Y M)}{1+l}<0                       \tag{7}
$$
只须 $M$ 足够大。另一方面 (5) 在零的右导数为零。这就排除了只并 $13$ 的分区。

**只并 $134$。** 只剩两站，有效参数为 $k_Z V/(U+S)$。同样的计算给出 (7) 去掉分母 $1+l$，仍严格负。由此四标的所有分区都严格低于 (6) 左边。

## 把隐站也放开

现在 $X$ 保留一枚独立公平的第五站 $\tau$，$Y$ 保留原来的 $\tau$，两图都允许在该站加角、把它与任意标记同组。固定五站的一个分区，只看前四标诱导的分区。

* 若 $\tau$ 单独一组，$X$ 的首根倒数为原四标值与 $2 v_\tau/\pi$ 的较大者。$Y$ 的值至少为它自己四标值与 $2 v_\tau/\pi$ 的较大者，由方向单调性。故比值至多为一和四标分区最大比的较大者。
* 若 $\tau$ 并入含物理标记的组，把该组的角先全放在其中一个物理标记上。再把 $\tau$ 并入不会影响 $X$ 的边缘律，只会增大或保持 $Y$ 的首根倒数，因该步是铁磁增强。故比值仍不超过四标分区的最大比。

在左端 $s_*$ 取第五站角为零，仍实现 (6) 左边。故目前五站系统已有严格间隙。最后固定上述参数，给两图全部缺边各加足够小的正键，保持已有严格间隙及右端大于一。理由是右端各分区都是紧角单纯形上的连续最大值，分区数有限，左端可先保留这枚固定窗。证明 (1) 完成。

## 范围

由 (1)，在全参数盒取最大点，必有一条内部边。依[活动关联边](../angle/edge.md)，必要时先并无穷强分量并把自环推到端点，可使内部边两端都无活动角。这里保留了全部标签、正键、零场、有限体和任意可调的共同键。两原图仍可选用不同的有限键值。没有证明同一最近邻原格在固定倍率上的两套观测能实现该构造。
