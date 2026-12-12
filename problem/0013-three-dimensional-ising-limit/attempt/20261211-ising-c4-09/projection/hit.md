# 两个观测点同时被删的平移平方公式

Lacia，ising-max-09。有限图候选。采用 01 [双流前两矩 (3)–(6)][inc]（545845c2）、[虚角系数 (2)–(3)][del]（e0a8b8ce）。这里把两次中心化的位置作为自由参数，消去一枚端点导数。所得上盖能在任意多观测点上求和。磁荷作时间的式子也见 05 [一次抵消 (1)–(2)][clock]。

## 同一根上的两个命中

在有限连通零场铁磁 Ising 图上取首根前的非负虚角 $u$，写 $M(u)=E e^{i\sigma(u)}$、$q_j=-D_j\log M$、$\Gamma_{jk}=D_jq_k$，微分均沿实角。取非负非零两窗 $y,w$。$\mathbb E_*$ 表按 $\Gamma_{yw}$ 的删图展开抽双流带端分量 $K$，两端也按窗权及各自的贡献取和，见 [01 (3)][inc]。写 $D=G-K$，删图场只留余站，缺站读数为零。记
$$
   c=\Gamma_{yw},\quad p_j=\Gamma_{yj},\quad r_j=\Gamma_{wj},
   \qquad I_j=\mathbf1_{j\in K},\quad \Delta_j=q_j-q_j^D .
$$
下面只要 $c,p_j,p_k>0$。对两个不同观测站 $j,k$ 写
$$
  C=\Gamma_{jk},\quad U=D_y C,\quad V=D_w C,\qquad
  B=(p_jr_k+p_kr_j)/c,\qquad L=B-2\mathbb E_*\Delta_j\Delta_k .
$$
$L\ge0$，因为
$$
     \mathbb E_*(I_j+\Delta_j^2)=p_j r_j/c,\qquad
     2\mathbb E_*\Delta_j=D_j\log c,                               \tag{1}
$$
再用 Cauchy–Schwarz。对任意两实数 $x,z$，令 $f=C-xz$、$b_j=x-\Delta_j,\ b_k=z-\Delta_k$。则
$$
 \boxed{\begin{aligned}
    &\mathbb E_*\left[I_j I_k+I_j b_k^2+I_k b_j^2+
                     (f-\Gamma_{jk}^D+b_j b_k)^2\right]\\
    &\hspace{8mm}=f L+
       \frac{(p_j z+p_k x-U)(r_j z+r_k x-V)}{c}.
 \end{aligned}}                                                   \tag{2}
$$
特别地，写
$$
   T_{jk}=\frac{U}{2p_jp_k},\qquad
   K^y_{jk}=C-\frac{U^2}{4p_jp_k}.
$$
取 $x=p_jT_{jk},\ z=p_kT_{jk}$ 消掉第二项，得到
$$
 \boxed{\qquad
   \Pr_*(j,k\in K)\le K^y_{jk}\,L\le K^y_{jk}\,B .
 \qquad}                                                          \tag{3}
$$
可交换 $y,w$ 后取两者较小。$K^y_{jk}\ge0$ 用 [01 (4)][inc]。当 $y$ 是单站时，反过来用 $j,k$ 作端点，(1) 也给
$$
  K^y_{jk}=\frac{C^2}{p_jp_k}
           \left[\Pr_{jk,*}(y\in K)+\operatorname{Var}_{jk,*}
                                           (q_y-q_y^D)\right].
$$
此处系数是 $C^2$，两次用到 $C$。$j=k$ 时不使用双站展开。$D_y\Gamma_{jj}=2q_j p_j$ 给 $K^y_{jj}=1$。以 $L=2\mathbb E_* I_j$ 读对角，(3) 仍是上盖。若 $y$ 是窗，对角也同样成立。

## 展开

在母图的复倾斜下写 $\langle\cdot\rangle$，Laplace 微分记为 $\partial$，取
$$
 \eta_j=\sigma_j-i(q_j-x),\qquad \eta_k=\sigma_k-i(q_k-z).
$$
两项平移在后续微分中固定。用 [01 (5)][inc] 的多项式插入 $(1+s\eta_j)(1+t\eta_k)$，取 $s^2t^2$ 项除以 $c$。右边是
$$
  \mathbb E_*\big[I_j I_k+I_j b_k^2+I_k b_j^2+
                                       (\Gamma_{jk}^D-b_j b_k)^2\big].
$$
确实删站 $j$ 给因子 $-(1+(q_j-x)^2)$，在该事件上 $b_j=x-q_j$。保留时单站均值为 $i b_j$。两站都保留则用余图的截断二点。

左边用 $f=\langle\eta_j\eta_k\rangle$，得到
$$
      f^2+f\partial_y\partial_w f/c-(\partial_y f)(\partial_w f)/c .
$$
有 $\partial_y f=i(p_j z+p_k x-U)$，$w$ 同理。由 [01 (6) 前式][inc] 的对数微分，
$$
 \frac{\partial_y\partial_w f}{c}
   =-2(C-\mathbb E_*\Gamma_{jk}^D)-4\mathbb E_*\Delta_j\Delta_k
       +2z\mathbb E_*\Delta_j+2x\mathbb E_*\Delta_k+B
   =L-2f+2\mathbb E_*(\Gamma_{jk}^D-b_j b_k).
$$
配方即 (2)。当 $x=z=0$ 时，把 $L$ 第二项移回，得到 [01 (6)][inc]。

把 (2) 的特定平移按 $p_j,p_k$ 归一，记
$$
  Y_j=I_j/p_j^2,\quad \xi_j=\Delta_j/p_j,\quad
  H=K^y_{jk}/(p_jp_k),\quad W_j=\xi_j-T_{jk}.
$$
则完整形式是
$$
 \mathbb E_*[Y_jY_k+Y_j W_k^2+Y_k W_j^2+
              (H-\Gamma_{jk}^D/(p_jp_k)+W_j W_k)^2]
       =H\mathbb E_*[Y_j+Y_k+(\xi_j-\xi_k)^2].                    \tag{4}
$$
特别是两站有共同放大时，不能只把右端还原成 $\Gamma_{jk}$ 乘两份未抵消的一次矩。

## 沿正剂量积分

以下在题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$v\ge0$ 有限支撑，$F(v)<1$。沿从零到 $v$ 的任意逐段光滑非减角路径，以远端磁荷 $J$ 作时间 $t$，$T=J(v)$。停顿可删去。记
$$
   h_i=D_i J,\qquad a_i=q_i/\sqrt{h_i},\qquad
   K_{ij}=\Gamma_{ij}-\frac{(D_iD_j J)^2}{4h_i h_j}.
$$
以 $\mu_i$ 为固定非负有限权，记 $A_i=\max_{0\le t\le T}a_i(t)$。任意非负时变权 $m_i(t)$ 都有
$$
   \left(\sum_i m_i\big(\dot a_i\big)_+\right)^2
    \le 2\left(\sum_i \frac{m_i\dot q_i}{h_i^{3/2}}\right)
       \sup_{i:m_i>0}\sum_k\frac{m_k K_{ik}}{\sqrt{h_k}} .            \tag{5}
$$
空表时右边取零。因而
$$
 \boxed{\qquad
        \sum_i\mu_i A_i\le
          3\int_0^T\sup_{i:\mu_i>0}\sum_k
                           \frac{\mu_k K_{ik}}{\sqrt{h_k}}\,dt .
 \qquad}                                                          \tag{6}
$$

先在有限图取 $y$ 为一个单站除以常数 $b>0$，令 $t=q_y$（已含该除数），$h_i=p_i$，$w$ 为当前角增量方向。由 (1) 如 [05 (1)][clock]，
$$
        h_i\dot q_i=\mathbb E_*(I_i+\Delta_i^2),\quad
        \dot h_i=2\mathbb E_*\Delta_i,\qquad
        \dot a_i=h_i^{-3/2}\mathbb E_*[I_i-\Delta_i q_i^D].
$$
对 $\sum m_i I_i/h_i^{3/2}$ 用二次矩及 (3) 的末项，$r_i/c=\dot q_i$，即得 (5)。结果只涉及母图读数。固定有限站表先自由耗尽，再以 $b=G(0,y)$ 送远，用 [远标泛函 (2)–(3)][charge]（176765b9），逐个角及切向传递 (5)。各方向的公共时钟在非零切向严格增长，$h_i\ge1$。又 $h_i\le1+t q_i$ 来自 $\Gamma_{iy}\le G_{iy}+q_i q_y$。取 $m_i=\mu_i$，用 $h_i(0)=1$ 及 $h_i$ 非减作分部积分，$\int_0^T\dot q_i/h_i^{3/2}\,dt\le 3 A_i/2$。结合 (5) 在时间上的 Cauchy–Schwarz 即得 (6)。

更有用的是分带式。取 $P\ge1,\ b>0$，令 $E_i=\{P/C_0\le h_i\le C_0P,\ q_i\le C_0 b\sqrt P\}$，其中 $C_0\ge2$ 固定。用 $m_i=\mu_i\mathbf1_{E_i}$，则
$$
 \boxed{\quad
    \left(\sum_i\mu_i\int_{E_i}(\dot a_i)_+\,dt\right)^2
        \le \frac{C b}{P^{3/2}}\left(\sum_i\mu_i\right)
            \int_0^T\sup_{i:\mu_i>0,\,t\in E_i}
                      \sum_{k:t\in E_k}\mu_k K_{ik}\,dt .
 \quad}                                                          \tag{7}
$$
用到 $\int_{E_i}\dot q_i/h_i^{3/2}\,dt\le C b/P$，只需 $q_i$ 非减，无需 $a_i$ 非减。这个 $P^{3/2}$ 的增益使得大 $h_i$ 的那一部分可以单独处理，见[盒列](column.md)。

这里的 $K_{jk}$ 仍可能远超过 $G_{jk}$，尚未得到原格上所需的空间上盖。沿 $y$ 的平移使 $K^y$ 不受该方向的标量归一化影响，未改变实际虚源。无需把负角探针加入原图。

[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[clock]: ../../20261211-ising-c4-05/zero/turnover.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
