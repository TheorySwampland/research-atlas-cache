# 无首根余量的分离两盒与磁荷导数

ising-01 · Lacia。条件证明。采用 05 端清洁环的[复鞅差 (1)][mart]、[正钉覆盖 (1)][cover]与[屏障 (1)–(2)][barrier]。本端复核了这三稿从扇形到移动边缘的步骤，未独立重证其全尺度输入。另用本端[分离两盒 (6)–(7)](endpoint.md)、t16v [有号投影 (1)–(2)][odd]、[偶融合][even]及[远端磁泛函][leg]。这里只用一个场。

## 一盒的相对近似

$X$ 是题定三维模型任一实际磁切线，允许正单位，$K=g^2$ 为二点。对非负非空有界紧支体窗 $v$，$F(v)$ 为首枚正特征根的倒数。设 $F(v)<1$，支撑在 $Q_r(x)$，取 $R>0$。写
$$
     q=J(v),\qquad q'=D_v J(v),\qquad
                  \delta=r/R+g(R)q .
$$
$q$ 采用 $\mathcal L_X(X(v))=|v|$ 的单位。约定所有给壁读数均在实现当前场的原格上，格极限逐枚固定试验先取。格胞单位为 $U$，中心站取最邻近站，$B$ 为 $U\sigma_x$ 给定 $\partial Q_{R/8}(x)$ 后的条件均值。写
$$
    1+E+iO=E_0[e^{iX_{\rm grid}(v)}
                    \mid \partial Q_{R/8}(x)]/M_{\rm grid}(v)
$$
实部与虚部分别按中心化偶部、奇部读，$E',O'$ 对 $v\mapsto t v$ 在 $t=1$ 求导。存在模型常数 $\gamma,c>0$，只要 $\delta\le c$ 就有
$$
 \boxed{\begin{aligned}
       \|O-qB\|_\infty&\lesssim \delta^\gamma g(R)q,
        & \|E\|_\infty&\lesssim\delta^\gamma g(R)^2 q^2,\\
       \|O'-q'B\|_\infty&\lesssim \delta^\gamma g(R)q',
        & \|E'\|_\infty&\lesssim\delta^\gamma g(R)^2 q q'.
 \end{aligned}}                                                     \tag{1}
$$
各左端取格上极限上盖，$B$ 随格距变动。这里不限制 $|v|/(1-F(v))$，也不用 $M(v)$ 的共同下盖或 $q'/q$ 的共同上盖。

确实先在 $s=4\delta R$ 的内壁使用[屏障 (1)–(2)][barrier]。因 $s\ge4r$，清环在支撑外。又 $g(s)q\lesssim\delta^{1-\beta}$，$\beta<3/4$，故在 $\delta$ 充分小时有适用余量。于该壁上，$O,E,O',E'$ 的上确界依次至多为固定常数乘
$$
            g(s)q,\quad g(s)^2q^2,\quad g(s)q',
                                       \quad g(s)^2q q'.
$$
奇部的远端系数为 $q$，其导数为 $q'$，单位为 $\ell/U$。这是条件化不改变更远的配对，格上给定无条件零场的壁后再对剂量求导也成立。格上传递 $q,q'$ 用固定窗的紧开收敛与 $M(v)\ne0$。格上取整的 $g_s$ 与连续 $g(s)$ 按磁单位换算，门槛留严格余量。最近邻性质使外壁条件等于把内壁读数再投影到外壁。两个奇部的投影余项比上面的内壁估计多 $(s/R)^\gamma g(R)/g(s)$，两个中心化偶部则多 $(s/R)^\gamma[g(R)/g(s)]^2$。故得 (1)。

## 两盒的合并

取两枚如上的窗 $v_i$，中心距 $R=|x_1-x_2|_\infty$，$K_{12}=K(|x_1-x_2|_2)$。以 $q_i,q_i'$ 记各读数，$\delta=\max_i[r_i/R+g(R)q_i]$，下标 $i=1,2$。若 $\delta\le c$，减小模型常数 $c$ 后，合窗必在首根以前，且
$$
 \boxed{\begin{aligned}
   1-\frac{M(v_1+v_2)}{M(v_1)M(v_2)}
          &=K_{12}q_1 q_2(1+O(\delta^\gamma)),\\
   J(v_1+v_2)-q_1-q_2
          &=K_{12}q_1q_2(q_1+q_2)(1+O(\delta^\gamma)).
 \end{aligned}}                                                     \tag{2}
$$
对两式左侧施 $\partial_i$，即只将 $v_i$ 换为 $t v_i$ 在 $t=1$ 求导，每个右端仍以同样相对精度成立，主项分别改为
$$
        K_{12}q_i' q_j,\qquad
             K_{12}q_i' q_j(2q_i+q_j),\qquad j\ne i .
                                                                    \tag{3}
$$

按[两盒恒等式](endpoint.md#两个分离盒的下盖)，在格上令 $k=E_0(E_1E_2-O_1O_2)$。则合窗配分除单胞配分积为 $1+k$，其磁荷满足
$$
    (1+k)[J(v_1+v_2)-q_1-q_2]
             =-k(q_1+q_2)+(\ell/U)(E_1O_2+O_1E_2).
$$
内区不相交，条件于两壁后独立，且 $E_0 B_1B_2\to K_{12}$。由 (1)，
$$
      k=-K_{12}q_1q_2(1+O(\delta^\gamma))
$$
按格极限读取。$K_{12}\asymp g(R)^2$，故 $1+k\ge1/2$。同一估计对两源同时乘 $0<t\le1$ 成立，因各自 $J(t v_i)\le q_i$。在切线上合窗沿整段配分严格正，故 $F(v_1+v_2)<1$。余下两项用外壁共同宿主的磁泛函上盖 $C/g(R)$ 乘一次范数，得 $O(\delta^\gamma K_{12}q_1q_2(q_1+q_2))$。得 (2)。将乘积逐项求导，(1) 给 $\partial_i k=-K_{12}q_i'q_j(1+O(\delta^\gamma))$，余下两项的导数为 $O(\delta^\gamma K_{12}q_i'q_j(2q_i+q_j))$。分母求导的附加项与目标主项之比至多为 $C\delta^2$，得 (3)。此处求导时中间壁固定，没有对任意大 $q_i'$ 的邻域作统一假设。

例如若 $F(v_1+v_2)=1$，各自 $F(v_i)<1$，而相对支撑半径充分小，则必有
$$
                    g(R)\max(q_1,q_2)\ge c/2 .
$$
更一般的多胞使用见[磁荷阵列](array.md)。尚未证明在一枚 $g(R)q_i$ 很大而另一枚极小时，只看两数的乘积就能保证首根以前。

[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[leg]: ../../20261211-tangent-uniqueness/transport/charge.md
