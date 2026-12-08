# 原双磁端单流的面键奇偶协方差

取[同一原切口和磁窗](two-unit-magnetic-turn.md)。在一份源恰为 $y,z$ 的高温奇偶图中，令 $b_e$ 为键 $e$ 的占据指标，取
$$
 U=b_{AB}-b_{CD},\qquad V=b_{AC}-b_{BD},\qquad
 d_0=(\tanh\beta_c)^{-1}-\tanh\beta_c .
$$
两个差取自同一个原流。写 $G_{yz}=G(y,z)$，$T=\{A,B,C,D,y,z\}$，$A_6^G=\langle\sigma_T\rangle_G$。逐面元、逐端点有
$$
 N_x=-\tfrac12d_0^2 G_{yz}\,\mathbb E^{yz}UV
     =\tfrac12d_0^2 A_6^G\,\mathbb E^T UV.                            \tag{1}
$$
在原非零接触记录上，两个边缘均值的乘积，在整个无限切面按绝对值相加只花
$$
 \gamma\sum_{x,y,z}\omega_{yz}G_{yz}
             |(\mathbb E^{yz}U)(\mathbb E^{yz}V)|
      \le C\delta_R^2/R,\qquad \delta_R=\chi_R/R^2.                  \tag{2}
$$
所以匹配原四、六次总余项所需的完整有向读数可归到这份双磁端单流的普通协方差：
$$
 -\tfrac12 r d_0^2\gamma\sum_{x,y,z}\omega_{yz}G_{yz}
            \operatorname{Cov}^{yz}(U,V)=\mathcal C_R+o(1).           \tag{3}
$$
(3) 是尚待证明的系数条件，两边之差与原 Ward 缺口至多相差 (2) 给出的量。

## 一份流上的折路

对每根面键的键能 $E_{ij}=\sigma_i\sigma_j$，翻转其奇偶去实现源切换。不同键上的多线性乘积可将各 $E_e$ 换为 $t+d_0 b_e$，其中 $t=\tanh\beta_c$，再取有源期望并乘相应自旋矩。[原高温图的逐键换源](four-odd-bond-balance.md) 另一方面逐自旋配置有
$$
 (E_{AB}-E_{CD})(E_{AC}-E_{BD})
       =2(\sigma_B\sigma_C-\sigma_A\sigma_D).
$$
分别插入 $\sigma_y\sigma_z$ 与 $\sigma_T$ 给 (1)。$UV\ne0$ 恰在一根横边和一根法向边为奇时发生，两个对边可有任意偶重数；符号只取决于未接奇边的角。真空的 $\mathbb E^0 UV=0$ 由任一中垂镜反射得到。

固定除面内四边外的全部奇偶，内部仅一份占据集及其补集可行。若它们均为两边折路，则两者等权，$U,V$ 分别变号，$UV$ 保持；在其它情形中，至少有一个差在两份记录均为零。因此给定外部的两个条件均值之积严格为零，$\mathbb E^{yz}UV$ 也精确等于面内条件协方差的平均。进一步在包含面元但无磁端的两镜对称盒中，固定盒外及过界的所有奇偶。内图只由边界站的给定奇度集决定。若该集合保持任一交换两面对角的中垂镜，则内图条件期望 $\mathbb E(UV\mid\text{外部})=0$。对嵌套的若干盒，可按满足该对称的最外一盒依次删去这些构形；每次判别只看相应盒外记录。在一份流中，无需观测盒外连通分划。

## 两个非零边缘均值在 Ward 单位下的代价

用 $E_1-E_2$ 指上下两横邻键能的差，$E_3-E_4$ 指左右两法向键能的差。由一次换源，
$G_{yz}\mathbb E^{yz}U=d_0^{-1}\langle(E_1-E_2)\sigma_y\sigma_z\rangle$，另一差同理。在面元至两端距离为 $\asymp l$ 的切盘或二倍壳，每个右侧均至多 $C a_l^2/l$，其中 $a_l=\chi_l/l^3$。具体地，关于交换两键的过键镜，将 $ab-a'b'$ 展成 $(a-a')(b+b')/2+(a+a')(b-b')/2$。每项在折叠图上有一枚奇端、一枚偶端；外磁端必须各接其一，任一磁端放置取绝对值后，域的 FKG 比较给普通磁腿乘一格磁差的上盖。这里所有磁端到面元仍有法向缓冲，与所选的是切向镜还是法向镜无关。[折叠两腿的比较](cut-connected-response.md) · [任意切向位置的格差界](translation-current-estimate.md)

在原落差记录上，整个端点权支撑有 $G_{yz}\ge c a_R$。[固定倍数的磁核下界](wrong-diagonal-turn.md) 故 (2) 的单个面元、端点对在乘回 $\gamma\omega_{yz}$ 前至多为 $C a_l^4/(l^2 a_R)$。每壳计 $O(l^2)$ 面元，磁窗总权为 $O(R/a_R)$；用 $a_l\le C\delta_R/l$，从 $l\asymp R$ 开始求二倍壳和即得 $CR a_R^2=C\delta_R^2/R$。这个估计在取因子积的绝对值后成立。它消去了两类面键各自响应外源的部分，余下同一份实际双磁流中两种横向差的相关性。

## 四个三角收缩图中的普通二点函数

同一阶一精度也能在四个局部收缩的铁磁图上用普通磁二点直接测量。对角 $s\in I=\{A,B,C,D\}$，令 $I_s$ 表示其余三枚角自旋相等的指示，$p_*=\langle I_s\rangle=(1+2G(q)+G(q+n))/4$。把这三枚角收缩成一站，保留所有原相邻耦合（平行键的耦合相加），记该图的 $y,z$ 二点为 $G_s$，并记 $\overline G=(G_A+G_B+G_C+G_D)/4$。这是把连接三角的两根键送到无限耦合得到的条件律，故 $p_*G_s=\langle I_s\sigma_y\sigma_z\rangle$ 且 $G_s\ge G_{yz}$。逐处定义
$$
                    H_x=\log\frac{G_A G_D}{G_B G_C}.
$$
有两个对数读数的绝对误差界，沿同一原记录成立：
$$
 \begin{aligned}
 \gamma\sum\omega_{yz}|N_x+2p_*\overline G H_x|
     &\le C\delta_R^2/R,\\
 \gamma\sum\omega_{yz}|N_x+2p_*G_{yz} H_x|
     &\le C\delta_R^2[R^{-1}+\epsilon(cR)].                          \tag{4}
 \end{aligned}
$$
第二式在弱分支只要 $\epsilon\le1$；正分支用[原近根回避输入](fixed-root-cancellation.md)。第一式在两分支都不需该输入。

事实上三个自旋相等的指示恰为四分之一乘一加其三个键对乘积之和。代入 $e_A=e_D=1,e_B=e_C=-1$，线性项逐个给 $N_x=-2p_*\sum_s e_s G_s$。对于水平方向相邻的两种收缩，有 $4(I_A-I_B)=(\sigma_B-\sigma_A)(\sigma_C+\sigma_D)$。竖直方向同理。上一节的两腿界便给任意两种收缩 $|G_s-G_{s'}|\le C a_l^2/l$。因 $\overline G\ge G_{yz}\ge c a_R$，四者与均值之比在大 $R$ 时一致趋于一。将 $\log(G_s/\overline G)$ 在一附近展开，一次项恢复精确有向和，逐端点余项乘回均值后至多 $C a_l^4/(l^2 a_R)$。应用 (2) 的壳求和即得第一式。

又 $|H_x|\le C a_l^2/(l a_R)$。局部偶算符 $I_s$ 的协方差界给 $|\overline G-G_{yz}|\le C\epsilon(cR)a_l^2$。因此更换对数读数的权后每处多花 $C\epsilon(cR)a_l^4/(l a_R)$，按原窗及二倍壳求和即得第二式。由此完整平面 Ward 条件只剩这四个局部收缩图的磁二点交比需满足 $-2p_*r\gamma\sum\omega_{yz}G_{yz}H_x=\mathcal C_R+o(1)$。四种收缩的共同磁化增益和把交比线性化的误差都已在原 Ward 单位得到控制。

## 用固定的有限铁磁耦合消去共同增益

可以用原磁权 $G_{yz}$ 并完全去掉 (4) 中的近根避让率。对每个三角的三对站各加同一耦合 $k\ge0$。三对自旋乘积之和为 $4I_s-1$，所以新图的磁二点恰为
$$
 G_s(\theta)=G_{yz}+\theta(G_s-G_{yz}),\qquad
 \theta=\frac{p_*(e^{4k}-1)}{1+p_*(e^{4k}-1)} .
$$
$\theta=1$ 仍指收缩图。令 $H_x(\theta)=\sum_s e_s\log G_s(\theta)$。取固定 $k=\log(1+1/p_*)/4$ 给 $\theta=1/2$。在同一非零接触记录、两个分支及整个切面，
$$
 \gamma\sum_{x,y,z}\omega_{yz}
 \left|N_x+2p_*G_{yz}\,[4H_x(1/2)-H_x(1)]\right|
       \le C\delta_R^3/R.                                           \tag{5}
$$
两次测量的耦合均独立于尺度和端点。为证，写 $u_s=G_s/G_{yz}-1\ge0$。由 $I_s$ 的三对展开和四点的交叉配对上界，$u_s\le C a_l^2/G_{yz}$；上一节给 $|u_s-u_{s'}|\le C a_l^2/(l G_{yz})$。标量余项
$$
 F(u)=4\log(1+u/2)-\log(1+u)-u,\qquad
 F'(u)=-\frac{u^2}{(1+u)(2+u)}
$$
在零点有二阶消失的导数。因 $\sum e_s=0$，每份误差由 $C G_{yz}(\max_s u_s)^2\max_{s,s'}|u_s-u_{s'}|\le C a_l^6/(l a_R^2)$ 上盖。乘每壳 $O(l^2)$ 的面元数与 $O(R/a_R)$ 的原磁权，从 $l\asymp R$ 起求和得到 $O(R^2a_R^3)$，即 (5)。

更一般地，对固定整数 $m\ge1$，取 $\theta_j=j/m$ 及 $c_j=(-1)^{j+1}(m/j)\binom mj$，$1\le j\le m$。将 (5) 中方括号换成 $\sum_j c_j H_x(\theta_j)$，其界为 $C_m\delta_R^{m+1}/R^{m-1}$。确实 $F_m(u)=\sum_j c_j\log(1+ju/m)-u$ 满足
$$
 F_m'(u)=-\sum_{j=0}^m\frac{(-1)^j\binom mj}{1+ju/m}
 =-\frac{m! (u/m)^m}{\prod_{j=1}^m(1+ju/m)}.
$$
通分或积分 $\int_0^1(1-t^{u/m})^m\,dt$ 即证。对四角之差再用中值定理，逐处界为 $C_m a_l^{2m+2}/(l a_R^m)$，壳和给上述次幂。这里控制的是用有限组真实铁磁二点读数替代剪切的误差；这些读数与固定平移接触之间的阶一差仍须估计。
