# 稀疏合窗按两枚不同盒标记求导

ising-05 · Lacia。条件证明。采用[标记切分 (1)–(6)](anchor.md)、09 [分离壁系数 (3)][distance]及其上游输入。这里辅助参数 $t$ 统计每盒归一消息的取用次数，不是对全部原始剂量的同步缩放。

## 命题

给[标记切分](anchor.md)中的每个中心配半宽 $\rho_i\ge1$ 的支撑盒，独立形式角表 $a_i$，非负包络 $v_i$ 各在首根前。置 $J_i=J(a_i)$，$q_i=J(v_i)$，$\mu,\Pi,L_{ij}$ 由[该稿 (1)](anchor.md)确定。要求
$$
     \xi=\max_i\rho_i/l_i+\sqrt\Pi\le c_0 .
$$
令
$$
  B_i(t)=1+t^2\left(\frac{\cos\sigma(a_i)}{M(a_i)}-1\right)
                     +\mathrm i t\,\frac{\sin\sigma(a_i)}{M(a_i)},
 \qquad
  \mathcal J(t)=
      \frac{\ell(\operatorname{Im}\prod_i B_i(t))}{E\prod_i B_i(t)} .
$$
虚部只作用于系数。对触及图样的级数定义
$$
      \|F\|=\sum_{m,\nu} T^m v^\nu
                  \big\|[t^m a^\nu]F\big\|_\infty .
$$
取 $T\ge1$ 满足 $T\sqrt\Pi\le c_1$，$c_0\le c_1$ 均充分小。对两个不同盒 $i,j$，在盒内取任意各一枚非负方向 $D_i,D_j$，$d_i=(D_iJ_i)(v_i)$，$d_j=(D_jJ_j)(v_j)$。则
$$
  \boxed{\qquad
      \|D_iD_j\mathcal J(t)\|\le C T^3 d_i d_j L_{ij}.
  \qquad}                                                          \tag{1}
$$
此外合窗在首根前，$\mathcal J(1)=J(\sum_i a_i)$。常数与盒数、两两距离比、各盒首根余量及方向无关。

## 归一消息与无标记上盖

用 $i,j$ 作两枚锚点构造[确定切分](anchor.md)。在节点 $D$ 将其中的 $B_k(t)$ 相乘，给定 $S_D$ 后的条件期望除以无条件期望，记为 $1+E_D+\mathrm i O_D$。两部分分别居中偶、奇。单叶无条件期望为一。非叶写 $1,2$ 为儿子，设
$$
 \begin{aligned}
       k&=E_0(E_1 E_2-O_1 O_2),\\
       I_D^o&=\mathcal P_D
                \frac{E_1 O_2+E_2 O_1-k(O_1+O_2)}{1+k},\\
       I_D^e&=\mathcal P_D
                \frac{E_1 E_2-O_1 O_2-k(1+E_1+E_2)}{1+k}.
 \end{aligned}                                                      \tag{2}
$$
$E_0$ 表零场期望。由壁的分隔性，$1+k$ 即相邻两级的配分比。叶处 $I_D^o=O_D$、$I_D^e=E_D$。于是
$$
       O_A=\sum_{D\preceq A}\mathcal P_A I_D^o,\qquad
       E_A=\sum_{D\preceq A}\mathcal P_A I_D^e .                    \tag{3}
$$
投影复合见[标记切分的整颗划归](anchor.md#整颗划归中心)。定义 $X_D=T H_D,\ Y_D=T g_D$。由[标记切分 (5)](anchor.md)，$\sup_D X_D\lesssim c_1$。

先证 $\|O_D\|\le A X_D,\ \|E_D\|\le B X_D^2$。叶壁距整份源有 $c l_k$ 的缓冲。先取半宽 $c'l_k$ 的内壁，取 $c'$ 充分小，由[单盒投影 (3)][distance]在内壁分别有 $C T g_{l_k}q_k,C T^2g_{l_k}^2 q_k^2$ 的上盖，投到叶壁不增。单叶矩形壁距中心至多 $l_k$，故满足所需界。叶奇部有 $\ell(O_D)=tJ_k$。在非叶，若后代已满足所称界，(2) 给
$$
     \|k\|<1/2,\qquad
     \|I_D^e\|\le C(1+A^2)X_D^2,\qquad
     \|I_D^o\|\le C(A,B) X_D^3 .
$$
这里及下文先预设有限的归纳常数，再取 $c_1$ 足够小，带额外两次 $X_D$ 的项可吸收。绝对和范数下乘积由卷积控制，分母逆用几何级数。将[标记切分 (4)–(5)](anchor.md)逐系数用于 (3)。叶奇主项用反链和，余项用 $K_1 H$，叶及非叶偶项用 $K_2 H^2$。非叶奇项直接用 $R H^3\lesssim\Pi H$，因为 $\ell$ 上盖为 $C/g_D$ 乘一次范数。依次取 $A$ 大到支付叶奇项，$B$ 大到支付所有偶项，最后取 $c_1$ 小到使 $C(A,B)T^2\Pi$ 充分小，完成归纳。各层比值在包络及其下全部点均与一相距小于 $1/2$，故实段 $t=1$、各原始角表同步从零变到 $v_i$ 时，合窗配分无零。

## 单标记

下文写 $O_D^i=D_i O_D/d_i$ 等，双标记除以 $d_i d_j$。零方向可略，非零方向 $d_i>0$。只在含相应标记的链上非零。先证
$$
       \|O_D^i\|\le A_1 Y_D,\qquad \|E_D^i\|\le B_1 X_D Y_D .        \tag{4}
$$
含标记的叶 $r_D\asymp l_i$，由锚点距各面至少 $c_*r_D$ 和叶壁距中心至多 $l_i$ 得到。故叶处由同一单盒方向式成立。后代满足 (4) 时，在非叶对 (2) 求一次导数得
$$
    \|(I_D^o)^i\|\le C(A_1,B_1) X_D^2 Y_D,\qquad
    \|(I_D^e)^i\|\le C(1+A_1+B_1 X_D^2)X_D Y_D .
$$
确实儿子 $Y\asymp Y_D$、$X\lesssim X_D$。$k$ 的导数需要一枚奇导数乘奇部，或一枚偶导数乘偶部。偶导数在偶增量中必然乘到另一枚偶部或 $k$，故含 $B_1$ 的部分多两次 $X_D$。

在锚点链上 $R(A,D)\lesssim g_A/g_D$。用 (3) 的奇部投影与[标记切分 (6)](anchor.md)，叶至多付 $C Y_A$，非叶至多付 $C(A_1,B_1)T^2\Pi Y_A$。偶部投影用
$$
       \sum_{D\preceq A,\ D\ni x_i}
           K_2(A,D) X_D Y_D\lesssim X_A Y_A ,
$$
这是 $K_1 H\lesssim H$ 及 $R(A,D) g_D\lesssim g_A$ 的推论。先取 $A_1$ 支付叶项，再取 $B_1$ 支付偶项，然后缩小 $c_1$。另一锚点同理。

## 双标记

写 $Z=T^2 L_{ij}$，在共同祖先链上同步证明
$$
 \begin{aligned}
    \|O_D^{ij}\|&\le A_2 Y_D Z,\\
    \|E_D^{ij}\|&\le B_2 Y_D^2+B_3 X_D Y_D Z .
 \end{aligned}                                                       \tag{5}
$$
叶双标记恒零。对 (2) 使用前面各界及后代的 (5)，略去 $D$ 下标，有
$$
 \begin{aligned}
    \|(I^o)^{ij}\|
       &\le C[(1+B_2)X Y^2+(1+A_2+B_3)X^2Y Z],\\
    \|(I^e)^{ij}\|
       &\le C[(1+B_2 X^2)Y^2+(1+A_2+B_3 X^2)X Y Z].
 \end{aligned}                                                       \tag{6}
$$
具体说，两枚单导数分别落在奇、偶部上付 $X Y^2$，落在两个奇部上付 $Y^2$。双导数落在奇部上，奇增量还要两次 $X$，偶增量还要一次 $X$。落在偶部上则奇增量还要一次 $X$，偶增量还要两次 $X$。$k^{ij}$ 至多为第二行的上盖。分母逆的二阶项另有两份单导数 $k^i k^j$，至多 $C X^2Y^2$，故不改这两式。

将 (6) 代入 (3)。对奇部，沿共同链有
$$
  \sum_D R(A,D) X_D Y_D^2\lesssim Y_A Z,\qquad
  \sum_D R(A,D) X_D^2 Y_D Z\lesssim T^2\Pi\,Y_A Z .
$$
分别用[标记切分 (6)](anchor.md)的第二式与第一式。对偶部，$\sum_D K_2(A,D)Y_D^2\lesssim Y_A^2$，因为每代另有 $(r_D/r_A)^\gamma$。另一项用 (4) 证明中的 $K_2$ 求和。于是依次固定 $B_2$、$A_2$、$B_3$，再取 $c_1$ 足够小即得 (5)。这个顺序保留了偶部中纯 $Y_D^2$ 的费用独立于 $A_2$。

根上 $\mathcal J(t)=\ell(O_{\rm 根})$，(5) 及 $C/g_{\rm 根}$ 的磁泛函上盖给出 (1)。所有代数运算亦可先逐个有限阶进行，非负绝对和上界保证最后传到全级数。记号中的 $t$ 可换成每枚叶独立的 $t_i$，绝对和给每枚变量相同权 $T$，上述证明逐行不变。

[distance]: ../../20261211-ising-c4-09/rank/distance.md
