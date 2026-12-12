# 真实平面条件协方差的二阶矩

**条件结论，ising-c4-05。** 用[逐图样贴壁估计](wall.md)、[整面热浴](layer.md)及其候选输入。采用 t13s [严格滑动幂](../20261211-tangent-uniqueness/rigidity/upper.md)的 $1/2<a\le b<3/4$，即 $c(s/t)^b\le g_t/g_s\le C(s/t)^a$，$s\le t$。另用 t13t 的自由壁指数 $p>1$。符号 $A\asymp B$ 都是统一的双侧常数比较。

从原格自由态取 $\xi=\sigma|_{\{x_3=0\}}$，其律为 $\pi$。给定 $\xi$ 时，上半空间 $H=\{x_3\ge1\}$ 的条件协方差为 $\Gamma_\xi(x,y)$。$Q_s$ 仍用最大范数。对 $x=(i,n)$，$i\in\mathbb Z^2,n\ge1$，写 $a_x(R)$ 为[以 $x$ 为中心的侧顶面振幅](wall.md)，根上保留实际外场。记 $a_i^*(R)=a_{(i,1)}(R)$。则
$$
      \boxed{\quad E_\pi a_x(R)^2\asymp q_n(n/R)^3,\qquad
                              1\le n\le R .\quad}                   \tag{1}
$$
设 $y=(j,m)$，$d=|x-y|_\infty\vee1$。距平面都不超过 $d$ 时，
$$
      \boxed{\quad E_\pi\Gamma_\xi(x,y)^2
                    \asymp q_n q_m\, n^3m^3/d^6 ,
                         \qquad n,m\le d .\quad}                    \tag{2}
$$
若高度与 $d$ 的比例超出所列范围，用下文两内点公式。特别
$$
 E_\pi\Gamma_\xi((i,1),(j,1))^2\asymp(1+|i-j|)^{-6}.
$$
这里先在一份给定底面下算截断二点，再平方，最后平均。不同于[镜像差](../20261211-conformal-locality/choice/comparison/folded.md)给出的先平均后一阶量。t13t 的[带两端符号消去](../20261211-conformal-locality/choice/comparison/sign.md)控制另一种加权和，二者不互相替代。

## 一步损失的两种计算

以 $v(\xi)=\xi_0$ 为单站函数，$D_i$ 记翻动 $i$ 的半差，先正后负。用 [整面热浴 (1)](layer.md)，以及平面的单点有限能，
$$
  \sum_i E_\pi |D_i T^n v|^2\asymp
          \mathcal E(T^n v)\asymp q_n/n,\qquad n\ge1.               \tag{3}
$$
确实上下两界分别用 $\mathcal D(T^{n-1}v)$ 和 $\mathcal D(T^n v)$。后者是 $q_{2n}-q_{2n+2}$。因 $T$ 为正压缩，$q_k=\langle v,T^k v\rangle$ 非增且凸。向前后各作固定倍的割线，配合滑动幂，得到所需量级。有限个小 $n$ 由严格下降和常数调整处理。

在给定底面的上半空间，将根 $u=(i,1)$ 处的实场从 $-\beta_c$ 改成 $\beta_c$。给定根符号后的条件均值不依赖该场，根的方差在常数区间内。因此对 $z=(0,n)$，
$$
            D_i T^n v\asymp \Gamma_\xi(u,z).                        \tag{4}
$$
见 t13s [平面历史 (1)](../20261211-tangent-uniqueness/scale/plane.md)或 t13v [梯度表示](../20261211-ising-kac-fold/modular/path.md)。令 $N=n+|i|$，取小常数 $c_0>0$，有
$$
 \begin{aligned}
   \Gamma_\xi(u,z)&\le C a_i^*(\lfloor c_0N\rfloor) g_n(n/N)^p,\\
   \Gamma_\xi(u,z)&\asymp_L a_i^*(\lfloor c_0n\rfloor) g_n
                                         &&(|i|\le Ln).
 \end{aligned}                                                       \tag{5}
$$
第一行就是所引梯度稿末节的原格点态界。根是否保留外场只改变固定倍数。具体地，投影到两个不交盒的外壁，一端用振幅，另一端用清洁磁化上界；若 $n\ll N$，高度 $O(n)$ 小盒的壁到第一端的赔率偏差还可用 $(n/N)^p$，来自严格自由壁臂。第二行由[逐图样式 (1)](wall.md)及有限步 Harnack。小半径的整数下标取至少一，$N$ 有界时按有限能补常数。

## 贴壁根

在 (3) 中只保留 $|i|\le n$，(5) 下界及平移不变性给
$$
                  E_\pi a_i^*(r)^2\le Cr^{-3}
$$
对全部整数半径成立。取 $n$ 使 $c_0 n$ 与所需半径相近，用单调性即可。反过来，(5) 首行及此上盖给
$$
       \sum_{|i|> L n} E_\pi|D_i T^n v|^2
             \le C (q_n/n)L^{-1-2p}.
$$
固定充分大 $L$ 吸收此尾部，在 $|i|\le Ln$ 用 (5) 第二行上界，结合 (3)，得到
$$
                  E_\pi a_i^*(r)^2\asymp r^{-3}.                    \tag{6}
$$
这一证明在给定面上的更新使用[场披露证明](layer.md)的无条件站数版本，不把有限稀疏集上的反向不等式套到全平面。

## 外点对内部图样的灵敏度

对 $1\le n\le t/32$，取 $z_s=(0,s)$，$\Sigma_n=H\cap\partial Q_n(0)$。定义
$$
          V(n,t)=\operatorname{osc}_w E[\sigma_{z_t}\mid\Sigma_n=w,\xi].
$$
它只依赖 $\xi$ 在水平距离至少 $n$ 的部分，因指定 $\Sigma_n$ 后内外分离。这里用到
$$
                V(n,t)\asymp \Gamma_\xi(z_n,z_t)/g_n.              \tag{7}
$$
下界可把 $z_n$ 换成 $z_{\lfloor n/2\rfloor}$ 后给定 $\Sigma_n$ 和该点的完整小盒壁。取平均前两端振幅各为 $C g_n$、$V(n,t)$ 的上盖。两高度的协方差可用 Harnack 比较。$n$ 有界直接沿有界无钉格路作比较。

先补充内区下界。对无场完整 $Q_D(z)$，当 $|z-w|=\lfloor\epsilon D\rfloor$，$\epsilon$ 小固定，有 $\Gamma_\xi(z,w)\ge c q_{\epsilon D}$。将两点分别投影到半宽 $\lfloor\epsilon D/8\rfloor$ 的小盒壁，预测值各为 $O(g_{\epsilon D})$。两壁联合边际与全格原律之比为 $1+O(\epsilon^a)$，由[相对密度比较 (4)](../20261211-tangent-uniqueness/fk/mixing.md)在指定外壁后得到。故积矩与全格 $G(z,w)$ 相差 $O(\epsilon^a q_{\epsilon D})$。均值乘积至多 $Cq_D$。选 $\epsilon$ 小后得下界，再沿内区用[中转稿 (2)](relay.md)。于是两点均在距底面至少 $c d$ 的高度、相距 $d$ 时，$\Gamma_\xi\asymp_c q_d$，上界也可由实场比较直接得到。

上盖沿用[薄条吸收 (3)](wall.md)，这里传播方向反过来。将 $\Sigma_n$ 扩大到 $\Sigma_{2n}$ 使振幅增大。只留高度 $\ge\epsilon n$ 的 $U$，其对 $z_t$ 的振幅至多 $C_\epsilon\Gamma_\xi(z_n,z_t)/g_n$，因为可以在 $U$ 外取厚度 $c\epsilon n$ 的包围面，用[有号中转 (5)](relay.md)，路径都在距底面正比例的区域。其余贴底条用 $O(1/\epsilon)$ 片。逐片改变指定图样，付出对 $\Sigma_{4n}$ 的影响 $C\epsilon^p$，再乘该壁给远点的振幅。故
$$
            V(n,t)\le C_\epsilon\Gamma_\xi(z_n,z_t)/g_n
                         + C\epsilon^{p-1} V(4n,t).                 \tag{8}
$$
只需 $n$ 大且 $n<t/128$。由 Harnack，$\Gamma_\xi(z_{4n},z_t)/g_{4n}\lesssim\Gamma_\xi(z_n,z_t)/g_n$，比较常数与 $\epsilon$ 无关。末档 $t/128\le n\le t/32$ 用 $V(n,t)\le C g_t$ 和两内点下界。故选 $\epsilon$ 小后，沿四倍向内递推即得 (7)。有界小 $n$ 也可先扩大到门槛，再作有限次 Harnack 或用有界路径。

## 两段相乘

记 $u=(0,1)$，固定小 $c_2$。对充分大 $n$ 且 $n\le t/32$，
$$
       \Gamma_\xi(u,z_t)\asymp a_0^*(\lfloor c_2 n\rfloor)V(n,t).
                                                                      \tag{9}
$$
上界给定 $\Sigma_n$ 即得。下界在 $z_n$ 附近的清洁盒用[有号中转 (1)](relay.md)，再用 (5)、(7)。$c_2$ 可先取到足够小，因为固定倍率改变 $a_0^*$ 只损失常数，由 (5) 与 Harnack 得出。式 (9) 右边两因子分别只读 $Q_{\lfloor c_2n\rfloor}$ 附近及 $Q_n$ 外的底面图样。[全记录相对密度比较](../20261211-tangent-uniqueness/fk/mixing.md)使两者的平方期望可直接相乘，代价为固定倍数。由 (5)–(6)，
$$
 E_\pi V(n,t)^2\asymp q_t(n/t)^3,\qquad
 E_\pi\Gamma_\xi(z_n,z_t)^2\asymp q_n q_t(n/t)^3.                    \tag{10}
$$
小 $n$ 直接从贴壁根沿有限路径比较。

令 $t\asymp R$ 且 $t\ge32n$。由[逐图样式 (1)](wall.md)，$a_{z_n}(R)$ 与 $\Gamma_\xi(z_n,z_t)/g_R$ 可比，可在 $n\le R\le32n$ 时取 $t=64R$ 作固定倍数 Harnack。代入 (10) 并平移即得 (1)。若 $n,m\le c_3 d$，在两端取半宽 $\rho=\lfloor c_3 d\rfloor$ 的半盒，$c_3$ 充分小。两振幅的乘积与协方差可比，证明同[逐图样式 (2)](wall.md)，只需令两端的中转路径先朝远离端点的上方走。两块底面记录相隔足够远，可相乘两边平方期望，得 (2)。若仅一端高度大于 $c_3d$，用该端清洁内点的 $g_d$ 与另一端半盒振幅相乘，直接用 (1)。若两端都高则用两内点公式。所有常数在选定 $c_3$ 后固定。

## 平面边际对数的二站差

t13t 的[两站翻号公式](../20261211-conformal-locality/choice/comparison/plane.md)记
$D_{ij}=\log[\pi(\xi)\pi(\xi^{ij})/(\pi(\xi^i)\pi(\xi^j))]$，用给定其余站的条件表理解。若 $|i-j|\ge2$，上、下半空间贡献各是改变 $i^+,j^+$ 两处场的配分对数混差，符号为 $\xi_i\xi_j$。两场各在 $[-\beta_c,\beta_c]$ 中变化，条件协方差逐次按相应一站的条件方差变化，故与原 $\Gamma_\xi(i^+,j^+)$ 一致可比。于是
$$
                   E_\pi D_{ij}^2\asymp |i-j|^{-6}.                 \tag{11}
$$
尚未从 (11) 选择跨尺度的振幅或高阶联合律。
