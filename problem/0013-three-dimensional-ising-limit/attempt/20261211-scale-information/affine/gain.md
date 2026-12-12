# 单向强倾斜的奇偶响应系数

ising-04，Lacia。固定 [一致屏蔽](stable.md) 的模型、记号和候选前提。再用原 t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)、[偶响应的严格幂 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)、[局部读数 (1)–(3)](../../20261211-tangent-uniqueness/transport/local.md)。主磁项直接复用 [单向倾斜 (2)、(5)](../../20261211-tangent-uniqueness/box/directed.md)。以下的新项是同一真自旋图样上任意阶条件响应的首项，尤其偶数阶条件累积量在尺度 $a^{-2}$ 上的随机误差也消失。

## 两类级数

$D_0\Subset D$ 固定，各 $f_j$ 支在 $D_0$，$f_j^N(z)=f_j(z/N)$。写 $V(f_j^N)=\int V(z) f_j^N(z)\,dz$，与前页单块读数 $V_i$ 区分。对物理单位的附加源 $h$ 取 $w=h^N/a$，置
$$
 \mathcal C_m(h;f_1,\ldots,f_m)
   =\frac{k^{m-1}}{N^3}
        \kappa_{h^N/a}\big(V(f_1^N),\ldots,V(f_m^N)\big),\qquad
 F=\prod_{j=1}^m f_j .
$$
一次累积量即均值。特别 $M_h(f)=E_{h^N/a} Z(f)=a\,\mathcal C_1(h;f)$。存在每阶有界的确定实数 $\gamma_m=\gamma_m(s,r,k)$，使
$$
 \boxed{\begin{aligned}
    a\,\mathcal C_m(0;f_1,\ldots,f_m)
               &=\gamma_m A(F)+O_{L^2}(N^{-\eta})
                                  &&(m\ {\rm 奇}),\\
    \mathcal C_m(0;f_1,\ldots,f_m)
               &=\gamma_m\int F+O_{L^2}(a^{-2}N^{-\eta})
                                  &&(m\ {\rm 偶}).
 \end{aligned}}                                                     \tag{1}
$$
这里与下文的 $\eta>0$ 可减小，只求固定有限阶数。每条误差可以在 $\|f_j\|_{C^8}\le1$ 的全部实窗上先取上确界再取外层二阶范数。因此在实际第一层上可重复选择测试，不必与第一层独立。对前两阶有
$$
                        c\le\gamma_1,\gamma_2\le C .                \tag{2}
$$
没有断言系数已有跨格距极限。

用 $V_i=V_i(1)$，令 $\kappa_\infty$ 表上一页末节零附加源时的全空间条件累积量。定义
$$
 \begin{aligned}
   T_i^{(m)}
     &= k^{m-1}\sum_{j_2,\ldots,j_m\in\mathbb Z^3}
             \kappa_\infty(V_i,V_{j_2},\ldots,V_{j_m}),\\
   \gamma_m&=
     \begin{cases}
       E T_0^{(m)},&m\ {\rm 偶},\\
       \displaystyle\lim_{L\to\infty}g_s\ell(T_{0,L}^{(m)}),
                                                   &m\ {\rm 奇}.
     \end{cases}
 \end{aligned}                                                       \tag{3}
$$
$m=1$ 时无求和。$T_{0,L}^{(m)}$ 把所有输入限制在离首块中心 $L/4$ 以内，并只对首块为中心、半宽 $L$ 的第二层自由盒按原规则加场。边沿单位块面取齐。$\ell$ 是第一层原格远端磁系数，$\ell(\xi_0)=1$。

由[一致屏蔽 (6)](stable.md)及末节的改变外围估计，(3) 的和在每个固定外层有限阶范数中绝对收敛，且
$$
   \|T_{i,L}^{(m)}-T_i^{(m)}\|_p\le C_{p,l,m} L^{-l}
                                \quad\text{对每个固定 }l .
                                                                    \tag{4}
$$
确实直径达到 $L/8$ 后用任意幂尾，较近的块组最多 $O_m(L^{3(m-1)})$ 个，每组用任意幂外部误差。一次矩只需用单向稿 (3) 及[混合长度稿 (4)–(5)](../../20261211-tangent-uniqueness/box/cross.md#局部指数矩)的局部换律。所有 $T$ 在 $\xi$ 全翻号时按 $m$ 的奇偶变号或不变。$g_s|\ell(W)|\le C L^\beta E|W|$ 对半宽 $O(Ls)$ 的第一层局部读数成立。故 (4) 的二幂展开也给出 (3) 的磁系数极限，且每个固定阶有共同上盖。只在局部截断后使用原格 $\ell$。

## 物理大窗的平均

先记一个只含第一层的结论。任意平稳整数块表 $T_i$，各项都是 $T_0$ 的原格 $si$ 平移，有一致二阶上盖和 (4) 的同样平移的局部二阶近似，且截断与原表有一致的翻号奇偶。令 $c_i=i+(\tfrac12,\tfrac12,\tfrac12)$。对紧支光滑 $f$，
$$
 \begin{aligned}
  \frac a{N^3}\sum_i f(c_i/N)T_i
       &=\gamma A(f)+O_{L^2}(N^{-\eta}) &&(T\ {\rm 奇}),\\
  \frac1{N^3}\sum_i f(c_i/N)(T_i-E T_i)
       &=O_{L^2}(a^{-2}N^{-\eta}) &&(T\ {\rm 偶}).
 \end{aligned}                                                       \tag{5}
$$
$\gamma$ 用 (3) 的磁极限。第一式是[单向稿 (5)](../../20261211-tangent-uniqueness/box/directed.md#确定磁系数)按二幂档应用，$f$ 用块中心而非角点的差由原格线性磁窗的二点行和支付。其常数只需固定支撑及 $f$ 的零、一次范数。

第二式先对只读半宽 $Ls$ 盒的中心化偶函数 $W$ 证明。两块相距 $d\ge C L$ 时，在两处分别围以半宽 $ds/4$ 的原格盒。给出两盒外记录后，内部条件独立。按[偶响应严格幂 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)，每处条件均值至多为
$$
       C\|W\|_2 (g_{ds}/g_{Ls})^2(L/d)^\epsilon .
$$
两端相乘后求和。近对直接用 $\|W\|_2^2$。将平均的二次矩乘 $a^4$，近对贡献至多 $C\|W\|_2^2 L^3 N^{4\beta-3}$，远对至多
$$
 \frac{C\|W\|_2^2 L^{4\beta+2\epsilon}}{N^3}
       \sum_{1\le |j|\le C_D N}
              (N/|j|)^{4\beta} |j|^{-2\epsilon} .
$$
缩小 $\epsilon$ 使 $4\beta+2\epsilon<3$。于是每档的二阶范数误差至多 $a^{-2}N^{-\epsilon}$ 乘 $L$ 的固定次幂与 $\|W\|_2$。按 (4) 的二幂差分求和即得第二式。此处用的是 $g_{Ns}/g_s$ 的真实比，若一开始把各端的偶响应都换成最坏下指数 $2\alpha$，一般不能得到 $a^{-2}$ 单位的小量。

## 窗在块内的一阶项

对 $m\ge2$，(1) 中的条件累积量可以先换成 $\kappa_\infty$，误差在二阶范数为 $N$ 的任意负幂。对直径超过 $c N$ 的块组用[长度矩 (6)](stable.md)，其余按首块外围换图，$c$ 取决于 $D_0$ 的缓冲。$m=1$ 直接引用单向稿，或对均值用同样的外部近似。

令第一变量在 $B_i$，每个窗在 $c_i/N$ 处展开到一次。不论其余变量在哪一块，有
$$
  f_j(z/N)=f_j(c_i/N)+N^{-1}(z-c_i)\cdot\nabla f_j(c_i/N)
                         +O(N^{-2}|z-c_i|^2\|f_j\|_{C^2}).
$$
前页的任意阶长度矩和多线性给出
$$
 \begin{split}
  \mathcal C_m(0;f_1,\ldots,f_m)
     &= \frac1{N^3}\sum_i F(c_i/N) T_i^{(m)}\\
     &+\frac1{N^4}\sum_{i,j,\ell}
        \left(\partial_\ell f_j\prod_{b\ne j}f_b\right)(c_i/N)
                                    T_i^{(m;j,\ell)}
        +O_{L^2}(N^{-2}).
 \end{split}                                                        \tag{6}
$$
$T_i^{(m;j,\ell)}$ 在 (3) 的对应槽内多乘 $(z-c_i)_\ell$，仍有 (4)。首块限制于 $D_0$ 的固定加宽内，其余块的常数或线性 Taylor 项可求和至无穷远。靠近首块支撑边缘的余项也付同样的二次窗范数。$m=1$ 时余项使用单位块中任意确定有界窗的一次条件均值二阶界，来自[单向稿 (3) 前的局部矩](../../20261211-tangent-uniqueness/box/directed.md#在相接格块上做局部预测)，不用对随机选取的块内窗取绝对值上确界。

标记的一次表 $T_i^{(m;j,\ell)}$ 的期望为零。关于首块中心作空间反射，保持两层格胞及其交叠量不变，坐标权反号。具体为每轴 $z\mapsto 2c_i-z$，格胞边界的选择无关积分。故偶数 $m$ 时，(6) 的第二行用 (5) 已小于所需误差。奇数 $m$ 时只需 $a/N\to0$ 有严格幂。首行应用 (5) 后，偶数阶的确定项用中点求积，误差为 $O(N^{-2})$，乘 $a^2$ 仍有严格幂。由此得 (1) 的固定窗版本，常数至多为各窗 $C^2$ 范数乘积的固定倍。

要先取上确界，取一个包住 $D_0$ 的固定大周期盒，作多维 Fourier 展开。每个模式乘一枚在 $D_0$ 邻域为一的固定内截断，单窗 $C^2$ 费用至多 $C(1+|n|)^2$。$C^8$ 单位球中系数至多 $C(1+|n|)^{-8}$，故各槽绝对可和。对多线性误差先逐项取绝对值，再取外层二阶范数即够。这样也处理了一次均值，未把随机窗与原格自旋当作独立。

## 确定两项正下盖

$\gamma_1$ 的正下盖正是[单向稿 (2)、(6)–(7)](../../20261211-tangent-uniqueness/box/directed.md)。第二项的级数非负，由 FKG。只取 $j_2=0$。在第一层给定时取两个独立的 $V,V'$。对固定大倍单位盒的第二层自由零场，
$$
            \Pr\big\{|V_0-V'_0|\ge c\big\}\ge c .
$$
二点下盖来自[完整小盒](../../20261211-tangent-uniqueness/harnack/local.md)，配 Wick 和 Paley–Zygmund 即得。实际条件律可以先用同场同一大盒自由边界下盖，按[任意背景比较 (3)](../../20261211-tangent-uniqueness/box/posterior.md)只付固定倍。在这个自由盒中，两份条件样本对两份零场样本的密度为 $e^{H+H'}/L(U)^2$，$H=k\int_{\rm 盒} U V$，$L=E_{V,0}e^H$。对独立的真实第一层和两个零场样本，该密度的倒数有一致一次矩，由[混合指数矩 (4)](../../20261211-tangent-uniqueness/box/cross.md#局部指数矩)、Jensen 和 Hölder 直接得到。故用 Cauchy 比较前述事件的概率，实场下仍有正下盖。于是 $E\operatorname{Var}_{\infty} V_0\ge c$，得 $\gamma_2\ge c$。此处使用有限体积比较再按 (4) 取极限。

**限制。** 以上未给 $\gamma_1$ 与 $\gamma_2$ 的次序，三阶以后的系数也未作定号。各系数都附带第一层的真实边际、第二层的条件配分分母和相应两张格表。尤其 $\gamma_1$ 不是普通梯度均值。
