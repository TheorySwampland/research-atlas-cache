# 固定端点配额时的树边单调性

在[端点稿](endpoint.md#正定性和逆映射)的有限图上按单站取 $V_i=\sigma_i$。固定每站配额 $\nu_i>0$，令正外场 $h_i$ 解
$$
                     h_i m_i=\lambda\nu_i,\qquad m_i=E_h\sigma_i,
                         \qquad \lambda>0 .
$$
记 $\dot X=\partial_{\log\lambda}X$，$\psi_i=\dot h_i/h_i$，$a_i=\dot m_i/m_i=1-\psi_i$，$G_{ij}(h)=E_h\sigma_i\sigma_j$，$\Gamma_{ij}=\operatorname{Cov}_h(\sigma_i,\sigma_j)$。单站额方程解的存在、唯一性和光滑性见端点稿。

**结论**　对任意有限森林、任意非负有限耦合，有
$$
                \frac12<\psi_i<1,\qquad
    \partial_\lambda\left[\frac{G_{ij}(h)-G_{ij}(0)}{\lambda}\right]<0
                  \quad\text{对每条树边 }ij .                      \tag{1}
$$
亦允许在一对不同分支之间增设强度为零的新边。等价地，$K=\log E_0e^{h\cdot\sigma}$ 在保持整张 $\lambda\nu$ 不变时，随任一树边耦合增加而严格增加。比较的是各站单独重新调过的外场。

**等价式。** 在任意有限图上，写 $p_i=h_i m_i$，$B_{ij}=h_i\Gamma_{ij}h_j$，$D=\operatorname{diag}(p)$。对数配额方向给 $(D+B)\psi=p$。若 $J_{ij}$ 改变且 $p$ 固定，隐式微分给
$$
 \left.\partial_{J_{ij}} K\right|_p
   =G_{ij}(h)-G_{ij}(0)-\sum_k h_k\psi_k\,\partial_{h_k}G_{ij}(h)
   =G_{ij}(h)-G_{ij}(0)-\dot G_{ij}(h).                            \tag{2}
$$
由 GHS，$D^{-1}B$ 各行和至多一且各项非负。因此 $\psi=\mathbf1-D^{-1}B\psi$ 有 $0\le\psi\le1$，例如映射保持闭立方体，仿射迭代取 Cesàro 均值给一个不动点，而解唯一。对角元严格正，遂有 $\psi_i<1$，再代回得 $\psi_i>0$。

## 定向删边量

每条定向树边 $i\to j$ 上，删除该边，保留完整模型当时的所有外场，令 $x_{i\to j}$ 为含 $i$ 的分支在 $i$ 的磁化，$\rho_{i\to j}=\dot x_{i\to j}/x_{i\to j}$。所有磁化都在 $(0,1)$ 内。写 $t_{ij}=\tanh J_{ij}$，$P(s)=\sinh(s)\cosh(s)$。由独立分支求和，
$$
 \begin{aligned}
     u_{k\to i}&=\operatorname{arctanh}(t_{ki}x_{k\to i}),\\
     H_{i\to j}&=h_i+\sum_{k\sim i,\ k\ne j}u_{k\to i},
                         & x_{i\to j}&=\tanh H_{i\to j},\\
     H_i&=h_i+\sum_{k\sim i}u_{k\to i},
                         & m_i&=\tanh H_i .
 \end{aligned}
$$
微分时 $J$ 固定，$\dot u_{k\to i}=P(u_{k\to i})\rho_{k\to i}$，从叶向内递推可知 $\rho>0$。因此
$$
 \begin{aligned}
 \rho_{i\to j}
   &=\frac{h_i\psi_i+\sum_{k\sim i,\ k\ne j}P(u_{k\to i})\rho_{k\to i}}
           {P(H_{i\to j})},\\
 a_i&=\frac{h_i\psi_i+\sum_{k\sim i}P(u_{k\to i})\rho_{k\to i}}
           {P(H_i)} .
 \end{aligned}                                                     \tag{3}
$$
两式分子都是消息速率与本站外场速率的非负线性组合。分母严格大于系数之和，因为 $P$ 在非负轴超可加且 $P(h_i)>h_i$。

固定一条边 $ij$，暂记 $x=x_{i\to j}, y=x_{j\to i}, t=t_{ij}$，$\rho_x,\rho_y$ 为相应速率。令 $p=txy$，只在本节作标量使用。由
$$
             m_i=(x+ty)/(1+p),\qquad m_j=(y+tx)/(1+p)
$$
得到
$$
 \begin{aligned}
 a_i&=c_i\rho_x+d_i\rho_y,\qquad a_j=d_j\rho_x+c_j\rho_y,\\
 c_i&=\frac{x(1-t^2y^2)}{(x+ty)(1+p)},\qquad
 d_i=\frac{ty(1-x^2)}{(x+ty)(1+p)},\qquad
 c_i+d_i=c_j+d_j=\frac{1-p}{1+p} .
 \end{aligned}                                                     \tag{4}
$$
$c_j,d_j$ 交换 $x,y$ 即得。特别
$$
 a_i-a_j
   =\frac{xy(1-t^2)}{(x+ty)(y+tx)}(\rho_x-\rho_y).                 \tag{5}
$$

## 最大值论证

令 $B_*=\max_{i\to j}(\rho_{i\to j}+a_i)$，这里只取有边的情形。任何入边 $k\to i$ 都有
$$
                    \rho_{k\to i}+a_i\le B_* .                    \tag{6}
$$
若 $\rho_{k\to i}\le\rho_{i\to k}$，用反向的定义即可。若大于，由 (5) 有 $a_i<a_k$，仍得上界。

假如 $B_*\ge1$，取实现它的边 $i\to j$。则 $\psi_i=1-a_i\le B_*-a_i$。由 (6)，(3) 第一式中的每个入边速率也至多为 $B_*-a_i=\rho_{i\to j}$。严格的系数和上界迫使 $\rho_{i\to j}<\rho_{i\to j}$，矛盾。因此
$$
           \rho_{i\to j}<\psi_i,\qquad \rho_{k\to i}<\psi_i .
$$
代入 (3) 第二式给 $a_i<\psi_i$。孤立点亦由 (3) 直接得到相同结论，故所有 $\psi_i>1/2$。

再取 (4) 中的边，记 $r=\max(\rho_x,\rho_y)$，$w=(1-p)/(1+p)$。两端均有 $r+a_i<1,r+a_j<1$。仅需对较大速率所在端使用 (4)，但要保留较小速率的贡献。确实两端 $a_i,a_j$ 都至少为 $w\min(\rho_x,\rho_y)$，故
$$
 r+w\min(\rho_x,\rho_y)<1,\qquad
       \rho_x+\rho_y<\frac{2}{1+w}=1+p .                           \tag{7}
$$
由 $G_{ij}(h)=(t+xy)/(1+txy)$，$G_{ij}(0)=t$，
$$
 \frac{\dot G_{ij}(h)}{G_{ij}(h)-G_{ij}(0)}
             =\frac{\rho_x+\rho_y}{1+p}<1 .
$$
这证明了 (1) 和 (2) 的严格正号。

上述删边分支在有环图一般不独立。至此只覆盖树中边及新接的桥。下文处理树中任意点对。

## 任意树上点对，包括新增弦

下文把 (1) 严格推广到同一森林中**所有**不同站 $i,j$，仍取各站正配额。特别允许添弦。该结论是给定森林处的方向导数，不把已经添完正弦耦合的有环图当作森林。为此先证明一个任意底图的条件磁化不等式。

### 对固定一站的两种条件磁化

正外场下在任意有限铁磁图中固定一站 $o$。记 $v_o=1-m_o^2$，写
$$
 E_h[\sigma_i\mid\sigma_o]=\alpha_i+b_i\sigma_o,\qquad
 b_i=\Gamma_{oi}/v_o,\qquad \alpha_i=m_i-b_i m_o .
$$
两者非负，分别由 FKG 与 $m_i-m_oG_{oi}(h)\ge0$ 的 GKS。$\alpha_i,b_i$ 都不依赖 $h_o$。有
$$
         -\partial_{h_k} b_i\le 2\alpha_i b_k
                  \qquad(k\ne o).                               \tag{8}
$$
确实，写 $\Gamma^\pm$ 为给定 $\sigma_o=\pm 1$ 的条件协方差，$G^\pm$ 为相应二点矩。则
$$
 -2\partial_{h_k} b_i
 =\Gamma^-_{ik}-\Gamma^+_{ik}
 =G^-_{ik}-G^+_{ik}+2(\alpha_i b_k+\alpha_k b_i).
$$
[切换三角式 (2)](order-budget-three.md#增边在三点上的作用)用于外场的自由鬼点和键 $o$ 到鬼点，给
$$
  \tfrac12(G^+_{ik}-G^-_{ik})
    =\operatorname{Cov}_h(\sigma_o,\sigma_i\sigma_k)/v_o
    \ge |m_k b_i-m_i b_k|=|\alpha_k b_i-\alpha_i b_k| .
$$
合并即得 (8)。$i=k$ 时 (8) 是等号。

### 一刀删除后整侧的界

取原树任一定向边 $o\to z$，记 $x=x_{o\to z}$，$y=x_{z\to o}$，$t=\tanh J_{oz}$，$c=ty$，$p=xc$，$M=\psi_o$。令 $m_i^\circ$ 为删除边 $oz$ 后含 $z$ 分支任一站 $i$ 的磁化。在原图按配额微分，删图上**代入同一份**随 $\lambda$ 变化的场。结论是
$$
           \boxed{\qquad \dot m_i^\circ\le \psi_o m_i^\circ
                    \quad\text{对整个 }z\text{ 分支成立}.\qquad} \tag{9}
$$

将 $o$ 一侧除 $o$ 外的站积掉，在 $o$ 得外场 $\operatorname{arctanh}x$。将该有效场设为零，$o$ 就成了无外场的悬挂叶，积去后不影响 $z$ 分支。此时 $m_o^\circ=c$，把它记作删图的附加根。于是
$$
 m_o=\frac{x+c}{1+p},\qquad
 m_i=\alpha_i+b_i m_o,\qquad m_i^\circ=\alpha_i+b_i c .
$$
由 (6) 之后的结论 $\rho_x,\rho_y<M$，由 (4) 有
$a_o\le M(1-p)/(1+p)$，故 $2M-1=M-a_o\ge2p M/(1+p)$。又 (8) 用在积去左分支的图上，因 $h_k$ 的速度非负，
$$
       -\dot b_i\le2\alpha_i\sum_{k\ne o} b_k\dot h_k
                 =2\alpha_i \dot c/(1-c^2).
$$
最后一个等号在有效场设为零时用响应公式。直接相减得
$$
 \begin{aligned}
 (M m_i^\circ-\dot m_i^\circ)-(a_o-a_i)m_i
       &=(2M-1)\alpha_i+b_i c(M-\rho_y)+(m_o-c)\dot b_i\\
       &\ge\alpha_i\left(2M-1-\frac{2p\rho_y}{1+p}\right)
                            +b_i c(M-\rho_y)\ \ge0 .              \tag{10}
 \end{aligned}
$$
所以若 (9) 在某站 $i$ 失效，必有 $a_i>a_o$，即 $\psi_i<M$。

从根 $o$ 沿树走向 $z$ 分支。附加根满足 $\dot c=c\rho_y\le M c$。设 $i$ 为第一处失效，其父站为 $j$。令 $u=x_{i\to j}$、$b=\tanh J_{ij}$。在子树中 $u$ 与删前相同。由沿边取条件均值，
$$
 m_i^\circ=A+B m_j^\circ,\qquad
 A=\frac{u(1-b^2)}{1-b^2u^2},\qquad
 B=\frac{b(1-u^2)}{1-b^2u^2}.
$$
微分得
$$
 \dot m_i^\circ= B\dot m_j^\circ+
      A\rho_{i\to j}\frac{1+b^2u^2-2bu\,m_j^\circ}{1-b^2u^2}.
$$
分式介于零与一，因 $bu\le m_j^\circ\le1$，前者可从反方向的非负消息直接得到。由 $\rho_{i\to j}<\psi_i<M$ 和父站未失效，右侧至多为 $M m_i^\circ$，矛盾。证得 (9)。上述论证在正边上直接适用，零边只需删去后按独立分支分别处理。

### 路径递推

固定一对不同站，按两者的 $\psi$ 值将较小者记作 $o$，另一端记作 $j$。令 $z$ 为从 $o$ 到 $j$ 的第一站，仍用 (9) 的约定。写 $Y=m_j^\circ$、$A=G^\circ_{zj}(h)$、$r_{uv}=G_{uv}(h)-G_{uv}(0)$。将 $oz$ 边放回去时，直接求和给
$$
 \begin{aligned}
 m_j&=\frac{Y+t x A}{1+txy},\qquad
 G_{oj}(h)=\frac{xY+t A}{1+txy},\qquad
 G_{zj}(h)=\frac{A+t xY}{1+txy},\\
 r_{oj}&=t r_{zj}+L,\qquad
 L=(1-t^2)\frac{xY}{1+txy}
             =(1-t^2)m_j\,\frac{x}{1+t x A/Y}.
 \end{aligned}                                                    \tag{11}
$$
这里用 $G_{oj}(0)=tG_{zj}(0)$。由 GKS，$\dot A\ge0$。所以
$$
 \dot{\log} L
 =a_j+\frac{Y}{Y+t x A}\rho_x
          +\frac{t x A}{Y+t x A}\left(\dot{\log}Y-\dot{\log}A\right)
 < a_j+\psi_o\le1 .                                               \tag{12}
$$
用到 $\rho_x<\psi_o$、(9) 和 $\psi_o\le\psi_j$。同一正耦合分支中 $A>0$，$z=j$ 时 $A=1$。故 $L-\dot L>0$。对路径长度归纳，在每一步都重新选取当前路径的起点，但所有速率均用**原图**的配额流。(11) 右边 $r_{zj}$ 也在原图上，恰能使用归纳假设。由此任意一对同分支不同站都满足 $r_{oj}-\dot r_{oj}>0$。若本来分属独立分支，$r_{oj}=m_o m_j$，而 $a_o+a_j<1$，结论也成立。
