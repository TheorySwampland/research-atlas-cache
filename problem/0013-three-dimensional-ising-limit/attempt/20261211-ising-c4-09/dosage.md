# 任意两条切线的小剂量比相位与加鬼首根

本端 ising-c4-09。在[变分稿](envelope.md)、[首根比较](limit.md)、[四点与虚增强](growth.md)所列实际切线条件下，使用[混合式](mixture.md)、[调和提升](axis.md)及[实场模序](deform/modulus.md)。这里把[交叉余项稿 (7)](cross.md) 上的实场强度限制除去。不需要共同伸缩回返。

## 定理

对题定模型的任意两条实际磁切线的正倍数 $X,Y$，设
$$
             k=\sup_{r>0} K_X(r)/K_Y(r)<\infty,\qquad
             l=\sup_{r>0} K_Y(r)/K_X(r)<\infty .
$$
$h,v$ 为非负光滑紧支体窗。$F^h$ 为加一枚自由鬼点，键取 $h$，在原空间读 $v$ 的首根倒数。$\phi(h,v)=\arg E e^{X(h)+\mathrm i X(v)}$ 取从虚部零的连续提升。存在模型常数 $\delta>0$，当
$$
                          k l^2 t^2\le\delta,\qquad t>0,
$$
有
$$
 \boxed{\qquad
       F_Y^{t h}(v)<1 \quad\Longrightarrow\quad
           F_X^h(t v/k)<1,\qquad
           \phi_X(h,t v/k)\le\phi_Y(t h,v).
       \qquad}                                                      \tag{1}
$$
特别地，对每个这样的 $t$，
$$
 \boxed{\qquad
       \sup_{h,v\ne0}\frac{F_X^h(v)}{F_Y^{t h}(v)}=\frac{k}{t}.
       \qquad}                                                      \tag{2}
$$
(2) 中 $h$ 也可限制为非零。小量条件不限制 $h$ 的大小、形状及 $v$ 与 $Y$ 侧首根的距离。若取 $X,Y$ 为同一条实际切线与其任意固定倍率的伸缩，两个有限性条件自动满足。

以下 $G$ 表格二点或真实切线二点 $K$，$T_{G,x}$ 为[变分稿 (1)](envelope.md) 的最小配对积，允许三个不同输入，$L_{G,x}(a)=G(x,a)$。窗写在某个插槽表示对该变量积分。常数独立于单位和窗。

## 正实场上三阶的逐点分配

先在格上固定 $h\ge0$。记实协方差为 $\Gamma$，对每个观测站 $x$，取
$$
  b_{xj}=\int_0^1\frac{\Gamma_{xj}(s h)}{G_{xj}}\,ds,\qquad
  a_{xj}=h_j b_{xj},\qquad
  \nu_{xj}=(2-b_{xj})a_{xj}.
$$
则 $0\le a_x\le\nu_x\le h$。由[变分稿 (6)–(8)](envelope.md)及其最后一次取权，有
$$
 \begin{aligned}
   &m_h(x)=G(x,a_x)
               \le G(x,\nu_x)-c T_{G,x}(\nu_x,\nu_x,\nu_x),\\
   &F(\nu_x)\le C .
 \end{aligned}                                                       \tag{3}
$$
补证第二行。任一 $w\le a_x$ 在各层 $B_j(x)$ 有 $\mathcal E(w_j)\le C|w_j|$，从而 $|w_j|\le C/\sqrt{q_j}$，其中 $\mathcal E$ 是三点直径能量。三标全处于相邻两层时，由能量准次可加得到合计至多 $C|w|$。层差至少二时，以最大层 $k$ 分组，贡献至多
$$
              C\sum_k q_k |w_k|\left(\sum_{j\le k}|w_j|\right)^2
                                   \le C'|w|
$$
由滑动幂。因此全窗的最坏子权 $\mathcal E(w)/|w|$ 也一致有界，再用[首根上盖](radius.md)及 $\nu_x\le2 a_x$。

有一个与 (3) **共用同一份** $a_x$ 的上盖，
$$
   0\le D_h(v):=-\kappa_{3,h}(\sigma(v))
        \le 6\sum_x v_x\, T_{G,x}(a_x,v,v).                         \tag{4}
$$
事实上，任意四个带标站、任意正实场 $H\ge0$，由[双流删图 (2)](../20261211-conformal-locality/choice/magnetic/delete.md)对 $\Gamma_{xj}$ 求两次导数得
$$
 \begin{aligned}
 -\kappa_{4,H}(x,j,y,z)
   =2G_{xj}\,E_D e^{-2A_{G,D}(H)}
       [\,\Gamma_{yz}(H)-\Gamma_{yz}^D(H)
               -2(m_y-m_y^D)(m_z-m_z^D)\,]
            \le 2\Gamma_{xj}(H)G_{yz}.
 \end{aligned}                                                       \tag{5}
$$
这里 $D$ 为删去 $x,j$ 的双流根分量后的余图。所有删图磁化都在同一正实场下，$m_i\ge m_i^D$ 来自 GKS。$\Gamma^D_{yz}\ge0$，$\Gamma_{yz}\le G_{yz}$。式 (5) 仅控制负四阶的上侧，未给绝对值控制。沿 $s h$ 从零积分并对三配对取最小，有
$$
 -\kappa_{3,h}(x,y,z)
       \le 2\sum_j\min\{a_{xj}G_{xj}G_{yz},
                           a_{yj}G_{yj}G_{xz},a_{zj}G_{zj}G_{xy}\}.
$$
对每一项，取使无权配对积最小的配对，再以 $a_{xj}+a_{yj}+a_{zj}$ 代替相应的 $a$。对 $v^{\otimes3}$ 积分得 (4)。同一论证适用于重合标记，先在有限图上证，再作自由耗尽。下侧是 GHS。

## 向切线传递权

(3)–(4) 在实际切线 $X$ 上同时成立，求和改体积分，$\nu_x$ 允许依赖 $x$ 选取，$a_x$ 使用同一实协方差核的积分。这里说明为何无需对 $\nu_x$ 选取可测版本。

在给出 $X$ 的格距列上，$x_s/s\to x$，场和测试窗按 $h_j^{(s)}=u_s\int_{\text{胞 }j}h$ 取格胞质量。对 $a_{x_s},\nu_{x_s}$，如[变分稿](envelope.md)末节，将质量各除以 $u_s$ 看作三维空间测度。它们的极限由 $h$ 控制。对 $a_{x_s}$ 有唯一的弱极限 $a_x$。确实对非负光滑窗 $f$，实倾斜下
$$
       u_s\Gamma_{x_s,f^{(s)}}(\lambda h^{(s)})
$$
收敛，对每个 $\lambda\in[0,1]$ 成立。把它写为 $u_s m_{x_s}(\lambda h^{(s)}+\epsilon f^{(s)})$ 对 $\epsilon$ 在零的右导数。固定 $\epsilon\ge0$ 的收敛见[变分稿](envelope.md)末节。二阶导有一致上盖，按[任意实场三阶 (6)](third.md) 绝对值至多
$$
                2 u_s G(x_s,f^{(s)})\sqrt{G(f^{(s)},f^{(s)})}.
$$
故差商传递成立。沿 $\lambda$ 用 $\Gamma\le G$ 作支配。取 $f=h g$，$g$ 为非负光滑紧支窗，把格胞上的 $g$ 换成胞中心值只带来趋零误差。所得极限唯一确定 $K_X(x,\cdot)a_x$，因一次核的近对角部分一致可积。$a_x$ 绝对连续且 $K_X$ 离对角严格正，故唯一。以 $x_s$ 取包含 $x$ 的格站也说明 $a_x$ 弱可测。

每一 $x$ 对 $\nu_{x_s}$ 取任一聚点 $\nu_x$，仍有 $a_x\le\nu_x\le h$。按[变分稿](envelope.md)传递一次项及三次项，得到 (3) 首行。第二行随固定子列的弱收敛传递。具体地，有界密度的弱收敛保证切线极限的磁窗均方收敛，格列上可先将极限密度在格胞上积分，并用真实二点核的分离收敛与近对角一致可积证明与原子窗的均方差趋零。Wick 及指数矩给整函数局部一致收敛，继而首根传递。此步同[极限稿](limit.md)的有界密度逼近。对 (4) 右边，固定 $x$ 用同样的弱收敛，每个配对积的两个核分别控制两组独立变量，近对角损失一致趋零。关于 $x$ 的积分有固定紧支上的常数上盖，因 $a_x\le h$。左边由指数矩和实倾斜固定阶矩收敛传递。于是
$$
             D_h^X(v)\le 6\int v(x)\,T_{K_X,x}(a_x,v,v)\,dx .     \tag{6}
$$

## 调和提升在另一条轴上的下界

在有限图或实际切线上，取 $p,u,b\ge0$，$F(b)+2F(u)<1$。写 $m_z(p)$ 为源 $z$ 下的磁窗均值。则有绝对常数 $c_1,C_1>0$ 使
$$
 \boxed{\quad
 \Re m_{u+\mathrm i b}(p)
    \ge G(p,u) + c_1 U(p,u,b,b)-C_1 U(p,u,u,u) ,
       \qquad U=-\kappa_4\ \text{为零场四点}.
 \quad}                                                            \tag{7}
$$

证明取
$$
        f(z)=\tfrac12\big[m_{zu+\mathrm i b}(p)
                            +m_{zu-\mathrm i b}(p)\big]-z G(p,u).
$$
它在 $|z|<2$ 全纯，由首根凸性和[有号无零域](signed.md)。它是实系数奇函数。设 $x=\Re z\ge0$，由[实部下盖](coefficient/minimum.md)和[正实部表示](../20261211-conformal-locality/choice/magnetic/odd.md)，
$$
                  \Re f(z)\ge m_{x u}(p)-xG(p,u)
                                  \ge -x^3 U(p,u,u,u)/6 .
$$
依[两轴稿](axis.md)的提升，$\Re f(z)/x+(2/3)U(p,u,u,u)$ 在半径二的四维球非负调和。中心值至少为
$$
                 C^b(p,u)-G(p,u)\ge U(p,u,b,b)/2 ,
$$
后一步由零场虚磁化展开的非负系数。用 Harnack 下盖实点 $z=1$ 的值即证 (7)。有界可测紧支的非负窗由光滑逼近及首根的连续性得到同式。

## 在观测站逐点比较

设 $F_Y^{t h}(v)<1$，下列各读数 $\nu_x,a_x$ 都从 $X,h$ 构造。由[首根比较 (2)](limit.md)与 (3)，有 $F_Y(t\nu_x)\le C t\sqrt l$。因 $kl\ge1$，$\delta$ 充分小时 $2F_Y(t\nu_x)<1/2$ 对每个 $x$ 成立。固定 $0\le s\le1/2$。由相位凸性，
$$
          \phi_Y(t h,s v)\le s\,\phi_Y(t h,v)<\pi/4 .
$$
$s=0$ 直接用零相位。于是从 $t\nu_x$ 到 $t h$ 的任意非负递增路径上，所有协方差的实部都逐项非负，由[扇形式 (5)](mixture.md)。此处用虚部固定为 $s v$。故对任意非负探测窗 $p$，
$$
          \Re m^Y_{t h+\mathrm i s v}(p)
                     \ge \Re m^Y_{t\nu_x+\mathrm i s v}(p).
$$
将 (7) 用于右边。取 $p$ 为收缩到 $x$ 的磨光概率窗。左边是有局部可积密度的线性泛函，因 Wick 和 $\left|E Y(p)e^{Y(t h+\mathrm i s v)}\right|$ 的级数上盖为 $C\,K_Y(p,t h+s v)$。右边 (7) 中两份四点分别以下、上侧的最小配对积代换，见[虚增强 (2)](growth.md)。对固定 $\nu_x$，所得逐点卷积对探测点连续，方法同 (6)。故对左边的每个 Lebesgue 点 $x$，都可用专属该点的 $\nu_x$，没有非可数多个条件的例外集问题。得到
$$
 \begin{aligned}
 \Re m^Y_{t h+\mathrm i s v}(x)
 &\ge t K_Y(x,\nu_x)
       + c_2 t s^2 T_{K_Y,x}(\nu_x,v,v)
       - C_2 t^3 T_{K_Y,x}(\nu_x,\nu_x,\nu_x)\\
 &\ge (t/k) K_X(x,\nu_x)
       + c_2 (t s^2/k^2) T_{K_X,x}(a_x,v,v)
       - C_2 t^3 l^2 T_{K_X,x}(\nu_x,\nu_x,\nu_x)\\
 &\ge (t/k) m_h^X(x)
       + c_2 (t s^2/k^2) T_{K_X,x}(a_x,v,v).
 \end{aligned}                                                       \tag{8}
$$
最后一行用 (3) 和 $C_2 k t^2 l^2\le c$。先对每个固定的 $s$ 以 $v(x)\,dx$ 积分，所得下盖已不含 $\nu_x$。再对 $s\in[0,1/2]$ 积分，用 $\phi_Y(t h,v)\ge 2\phi_Y(t h,v/2)$ 及 (6)，即
$$
         \phi_Y(t h,v)\ge (t/k)m_h^X(v)+c_3(t/k^2)D_h^X(v).        \tag{9}
$$

## 加鬼首根

设 $w=t/k$。则 $F_X(w v)\le C t/\sqrt k\le C\sqrt\delta$。当 $F_X^h(w v)<1$ 时，[两轴稿 (2)](axis.md)给
$$
                   \phi_X(h,w v)\le w m_h^X(v)+C_0 w^3 D_h^X(v).
$$
因 $t^2/k\le k l^2 t^2$，这不超过 (9)。若 $X$ 侧先碰到加鬼首根，按径向从零增至首次相碰，原图仍在首根前，左侧相位趋于 $\pi/2$，与右侧相位严格小于 $\pi/2$ 矛盾。证明 (1)。

固定两窗后按 $v$ 的齐次性得到 (2) 的上盖。反向由[远距复制 (1)](balance.md)与[精确实场磁化比 (2)](envelope.md)。下界允许所有非零非负实窗，故亦得到所述非零版本。

这只覆盖一段剂量比。在归一化相同的切线之间尚未证明可令 $t=1$ 并取得足以选择全律的比较。
