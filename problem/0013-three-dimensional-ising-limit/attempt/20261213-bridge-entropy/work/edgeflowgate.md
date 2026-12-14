# 单站到折角外壁的振幅，由一枚清洁磁窗支付

## 1　一个不要求壁平整的估计

固定题定三维格。沿用[侧边稿](noiseedge.md)所引的任意公共钉扎下分离赔率和磁滑动幂，特别
$g_R/g_r\le C(r/R)^\alpha$，$\alpha>1/2$。另采用 t13v [有序翻转 (2)–(4)][flip]、t13s [分歧簇 (2)–(3)][sector]和[局部 Harnack][har]的候选输入。以下为纸面候选。

记 $B_r(i)$ 为最大范数闭格盒，$\partial B_r(i)$ 为内表面。用 $x$ 为第一坐标，$D$ 为另两坐标上的任意轴向格矩形，规定
$$
   i=(0,u),\qquad u\in D,\qquad
   M=(\{1,\ldots,N\}\times D)\ \cup\ (\{0\}\times D_0),
                      \qquad D_0\subset D\setminus\{u\}.
$$
记 $\mu$ 为给定 $M$ 上任意自旋图样的原格条件律，$\Gamma_\mu$ 为其协方差。可再给定距 $i$ 至少 $20r$ 的任意一批站。定义
$$
 A_i(l)=\operatorname{osc}_{\partial B_l(i)}
                     E_\mu[\sigma_i\mid\partial B_l(i)] .
$$
只在未固定的壁点上变动。最近邻性使它只读该盒内部及壁上的钉扎，且在同一条件下随 $l$ 非增。

取 $N\ge 16r$，$Y$ 为一枚非负权归一磁窗
$$
                    Y=\sum_z p_z \sigma_z/g_r,\qquad
                  p_z\ge0,\qquad\sum_z p_z=1 ,
$$
支撑在 $-11r\le x\le -8r$、横向距 $u$ 至多 $4r$ 的区域。实际上只要到下文第 3 节的清洁片有统一清洁道路即可。则任意 $\varepsilon>0$ 有 $C_\varepsilon,r_0(\varepsilon)$，对全部 $r\ge r_0$，
$$
 \boxed{\qquad
       A_i(16r)\le \varepsilon A_i(r)+
                         C_\varepsilon\,\Gamma_\mu(\sigma_i,Y).
                         \qquad}                                   \tag{1}
$$
误差乘的是较近壁上的实际振幅，允许其任意小。估计对 $D,N$、格位置、已读集合 $D_0$ 和全部图样一致。它也适用于反向和各格平移。重要之处是 $u$ 到 $D$ 边缘的距离可以为零。

## 2　在一份共同的分歧图上合并清洁小块

先说明所用的局部比较。根 $i$ 在任何固定针表之外。在比较给定 $\sigma_i=+,-$ 的两份条件律时，用 t13v 的分歧实簇 $K_i$。若 $J=B_s(z)$ 有 $B_{Ls}(z)$ 的完整、未钉扎缓冲且 $i$ 在缓冲外，$L$ 固定充分大，则
$$
 \begin{split}
  \Pr(K_i\cap J\ne\varnothing)
            &\le C\,\Pr(w\in K_i)/g_s,\qquad w\in J,\\
  \Pr(v\in K_i)&\le C\,\Pr(w\in K_i),\qquad v,w\in J,\\
  \Pr(w\in K_i)&=\Gamma_\mu(\sigma_i,\sigma_w)/
                                      \operatorname{Var}_\mu(\sigma_i).
 \end{split}                                                       \tag{2}
$$
这些界都在**未因观察 $J$ 另行改动的同一份图**上。对任意并集 $U$ 和模至多一的 $U$ 读数 $P$，
$$
      |\Gamma_\mu(\sigma_i,P)|\le
          \operatorname{Var}_\mu(\sigma_i)\Pr(K_i\cap U\ne\varnothing).
                                                                    \tag{3}
$$
于是允许在右边用覆盖求和。仅有各块的边际总变差上盖，不足以作同样推论。

说明任意外图样及第二行。有限自由图中把 $i$ 当唯一分歧端，其余公共针均为一致端。按[有序翻转][flip]，参照律中将一致端符号全取正，原律的无号记录由参照律条件到异号端间没有一致实键通路的事件得到。设 $V$ 为所有碰到一致端的一致实簇之并。取[分歧簇][sector]中的 $L_0$，再取 $L$ 足够大，参照律下 $V$ 避开 $B_{L_0s}(z)$ 的概率至少 $1/2$，只需该稿 (2) 及其不规则外图版本。此避开事件、异号端不连事件和 $K_i$ 命中 $J$ 的事件均沿分歧域增、一致实键减的序递增。故在原图样下，也至少有一半命中概率留在避开事件内，命中一枚 $v$ 同理。

给定 $V$ 及所揭实键，在后者情形，翻转第二副本得到两层零场铁磁图，$i$ 的两副本并作一点，清洁内盒两层完整无层间键。命中 $J$ 的概率由该稿 (3) 的双层比较控制，命中 $v$ 与 $w$ 的概率就是同一外端到该层两点的二点，用同稿的任意外图 Harnack 比较。平均即得 (2) 前两式。最后一式和 (3) 来自交换整簇的两份自旋并用单站条件公式。固定针未必在一张规则表面，以上只在清洁小盒内要求完整格。送自由外壁到无穷即可用 (2)–(3) 的联合推论。特别在给定针后，若 $v,w$ 之间有有限步固定比例的清洁 Harnack 链，远离 $i$，则
$$
            \Gamma_\mu(\sigma_i,\sigma_v)
                      \asymp \Gamma_\mu(\sigma_i,\sigma_w) .         \tag{4}
$$

## 3　留下的细缝只花一次小量

取 $s$ 在 $[3r,4r]$，选到使以 $i$ 为心的立方壳 $S=\partial B_s(i)$ 的两组横向面到 $D$ 对应四条边所在直线的同向坐标差均至少 $c r$，$c>0$ 充分小固定。至多避开固定个短区间。

在 $S$ 未钉站中，令 $U$ 为距实心格柱 $\{0,\ldots,N\}\times D$ 至少 $\delta r$ 者，余为 $E$。零层 $D\setminus D_0$ 中落在 $S$ 的站也归 $E$。取 $0<\delta\ll c$。则 $E$ 可以用至多 $C/\delta$ 个直径 $O(\delta r)$ 的块盖住。确实在正向端面只需盖矩形边条，负向端面没有近柱点。横向面因已避开平行的柱边，可能留下的只是高度零附近条带、与另一横向边相遇的条带。该断言在 $\delta r\ge 2$ 使用，允许整数舍入。

$U$ 能用至多 $C_\delta$ 枚半宽 $c_\delta r$ 的小盒盖住，各有 (2) 的缓冲。每个中心都能沿先向负轴、再横向的路到达 $Y$ 的任一测试点。若开头就处于 $x\le-c'\delta r$，可先在负侧移开根的邻域。若开头在正侧或紧贴零层，横坐标已经在 $D$ 外留有 $\gtrsim\delta r$ 的距离。整个路径可避开根、柱子和所有附加钉扎至少 $c''\delta r$。故按 (2)–(4)，对任意 $U$ 读数 $P$ 有
$$
                 |\Gamma_\mu(\sigma_i,P)|
               \le C_\delta\|P\|_\infty\Gamma_\mu(\sigma_i,Y).       \tag{5}
$$

取外层 $\partial B_{16r}(i)$ 的一枚指定允许图样事件 $J$，先将 $\sigma_i$ 预测到 $\partial B_r(i)$ 得 $f$，将 $\mathbf1_J/\mu(J)$ 预测到 $\partial B_{8r}(i)$ 得 $g$。按最近邻分隔及固定缓冲赔率，
$$
  \Gamma_\mu(\sigma_i,\mathbf1_J/\mu(J))
     =\Gamma_\mu(f,g),\qquad
       \operatorname{osc} f=A_i(r),\qquad 0\le g\le C .
$$
给定 $S$ 上所有未钉站，$f,g$ 独立。先揭开 $U$，再逐个揭开上面覆盖 $E$ 的小块（减去已揭部分）。条件平均鞅分解给
$$
       \Gamma_\mu(f,g)=
       \Gamma_\mu(\sigma_i,E_\mu[g\mid U])+
                 \sum_m E_\mu[\Delta_m f\,\Delta_m g].
$$
第一项用 (5)。在每一步已钉表给定下，直径 $C\delta r$ 的新增资料到 $f,g$ 支撑距离都至少 $c_1r$，故按实场赔率两份增量逐图样至多为
$C\delta^\alpha A_i(r),C\delta^\alpha$。因而和的绝对值至多
$C\delta^{2\alpha-1} A_i(r)$。用外壁的两种图样相减，选 $\delta$ 使误差系数小于 $\varepsilon$ 即得 (1)。这里正是三维磁下指数严格超过 $1/2$ 带来相对小量。

[flip]: ../../20261211-ising-kac-fold/extremal/order.md
[sector]: ../../20261211-tangent-uniqueness/box/sector.md
[har]: ../../20261211-tangent-uniqueness/harnack/local.md
