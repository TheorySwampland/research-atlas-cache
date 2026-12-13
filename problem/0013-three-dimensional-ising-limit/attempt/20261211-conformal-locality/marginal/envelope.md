# 单磁调制波的相位与慢变部分

Lacia。采用[反向速度](carrier.md)、[非驻相 (3)–(6)](offaxis.md)的三维临界最近邻自由态和全部候选上游。对任意实际磁切线，设
$$
    u=J_X[(m^2+z)^{-j}],\quad
    A_k=G(e^{ikx}),\qquad
    R_k=\exp\big(-2i S\arctan(k/M)\big).
$$
$j\ge1$ 固定，$z$ 在固定正紧段。$R_k$ 只去掉转动相位，不含横反射。这里研究奇磁预解波的通常范数，另见 02 [剪切调和波移频 (1)–(2)][chirp]对偶扇区特定输入的能量图恒等式。两者输入不同。

## 结论

固定 $d\ge1$，$P=\mathbf1_{M\le C q^d}$，$q\ge2$，$t\in[1/2,2]$。对任意 $\epsilon>0$，存在依赖 $q$ 的光滑向量函数 $V_q$，使
$$
  \boxed{\begin{aligned}
      \sup_t\|P R_{qt} A_{qt} u-V_q(t)\|&\le C q^{-1},\\
             \sup_t\|\partial_t^m V_q(t)\|&\le C_{m,\epsilon}q^{\epsilon m}
                                                &&(m\ge0).
   \end{aligned}}                                                   \tag{1}
$$
常数对 $X$ 一致，不按输出自旋截断。实际上可把 $P$ 换成恒等，尾部用 $d\ge 2$ 时的质量图。于是
$$
 \boxed{\quad
   \big\| A_{q+h}u-
       e^{\,2iS(\arctan((q+h)/M)-\arctan(q/M))}A_q u\big\|
                    \lesssim_\epsilon q^{-1}+|h|q^{-1+\epsilon},
                   \qquad |h|\le q/2 .
        \quad}                                                      \tag{2}
$$
这里不宣称未作近似的 $R_{qt} A_{qt}u$ 有任意高阶强导数。

## 在横位置原点作用一次应力

仍从有限中心窗和消矩磁输入 $w=J f_\omega$ 开始，$\omega$ 紧支于固定正段，矩阶按精度取。固定实偶光滑 $\chi$，支在足够小的零邻域，逆变换 $\ell$ 满足 $\ell(0)=1$。取 $1\le L\le q$，将 02 [对楔窗 (2)][aperture] 的横窗换成
$$
       \chi_L(k)=L\chi(Lk),\qquad
       u_0(b,k)=B_+(b)\chi_L(k)w .
$$
对 $q/4<k<4q$，外部 $b$ 在固定正紧段上，有
$$
             H_{\delta_0} u_0
                  = b B_+(b) G(e^{ikx}\ell(x/L))w .               \tag{3}
$$
按横 Fourier 逆变换计算，$\delta_0$ 要求 $Y+x=0$，所以得到 $\ell(-x/L)e^{ikx}$。只在指定外带读此式，令测试的 Fourier 窗在 $[q/8,8q]$ 为一，支于稍大正段，等式已精确成立。必要的常数按横 Fourier 规范吸收进平台。

按[调制稿 (4)](carrier.md)，在 $t=k/q$ 留稍大紧窗、$b$ 留正紧窗、$M\le Cq^d$ 处将左侧换成 $D_n j_0(\delta_0)$，$n=q^\rho$。误差在普通二次范数中可取 $O_N(q^{-N})$。右端半光线波也可先用同一平台，因为平移转移已截到 $C n$。下文把半光线波的外变量记为 $a',b',k'$。逐个 $a\asymp A\gtrsim q^2$ 的带先给它加上非驻相稿 (3) 的光滑截断，$a'\asymp A,\ k'\asymp q,\ b'\lesssim n$。

说明宽度 $L$ 对 02 [有界近似 (3)–(4)][tally]的影响，避免用一枚固定 $\chi$ 的隐常数。两窗关于 $k$ 的 Fourier 表达到任意固定阶 $s$ 微分时，$\chi_L$ 多付至多 $L^{1+s}$。只为估计物理窗对横变量的一次积分，使用至多两次 $k$ 导数已经够。时空平移导数只乘动量，$u,v$ 方向的衰减、开楔边的平坦性及大 $a,b$ 转移尾只用 $a,b$ 导数与相应权，故提高近似精度时该 $L$ 幂不增。真空卷积误差亦只须 $\chi_L$ 的二次范数。因此近似步骤中 $L$ 只付固定幂，在给定 $\rho$ 后仍可提高消矩和有界近似阶来支付。对 $D_n$ 的第 $m$ 个 Lorentz 导数，平移卷积核至多多用 $m$ 个 $k$ 导数，得
$$
                 \|\operatorname{ad}_N^m D_n\|
                            \le C_m n^{C_m} L^{m+C_0}.              \tag{4}
$$
$C_0$ 与 $m$ 及近似阶无关。这里 $N=i(k\partial_b+a\partial_k)+MS/b$ 是反向零旋转。截断大转移后 (4) 用同一平移卷积证明，或对转移截断本身作 Lorentz 微分。截断误差只在普通范数要求高阶精度。

## 整段微分

有 $N a=a N$。由非驻相稿 (4) 在 $y=0$ 及 (4) 的乘积法则，
$$
       \|\mathbf1_{\rm out} N^l D_n j_0(\delta_0)\|
               \le C_l q^{C_d} n^{C_l} (A/q)^l .                   \tag{5}
$$
此处 $\mathbf1_{\rm out}$ 是上述带，微分先于输出截断，在输入则先用稍大平台。$L\le q\lesssim A/q$ 恰可支付 (4) 的 $L^l$，$C_d$ 不随 $l$ 增长。有限中心窗的真空谱上盖和带体积的用法同非驻相稿。

保持 $a$ 的坐标中有
$$
          R_k N w=i a\partial_k\big|_a(R_k w),\qquad
                       db\,dk/b= da\,dk/a.
$$
确实 $i\partial_k R_k=B_k R_k$。乘 $R_k$ 后在 $a$ 上积分，用一枚 $\omega_0(b)$ 支于 $1<b<2$，使 $\int \omega_0(b)bB_+(b)db/b=1$，其中 $b=(k^2+M^2)/(2a)$。这个外部积分对 (3) 提出所求内部波。$q\partial_k|_a$ 每次作用于 $\omega_0(b)$ 只付固定常数，作用于旋过的近似波，按 (5) 用 $q/a$ 抵消 $A/q$。每个 $k,M$ 所见的 $da/a$ 体积一致有界。对 $a$ 带用 $\log q$ 的粗和即可。故在 $1/3<t<3$ 有光滑近似 $W$，
$$
 \begin{aligned}
 \|W-P R_{qt}G(e^{iqt x}\ell(x/L))w\|_{L^2(dt)}
                 &\le C_K q^{-K},\\
 \|\partial_t^l W\|_{L^2(dt)}
                 &\le C_l q^{C_d} n^{C_l}.
 \end{aligned}                                                      \tag{6}
$$
这里只要求预先给定的有限个 $l$。中心积分也在范数内。中心参数 $\tau$ 可取 $q_\tau=e^\tau q,\ L_\tau=e^{-\tau}L$，$L_\tau$ 下端在固定正数即够，$n$ 取共同值。取 $\omega_\tau$ 时按调制稿用有限阶可和的中心 Fourier 级数，截断与上述算子均可取关于 $\omega$ 线性。带的常数可放大，$R_k$ 的商 $k/M$ 不变。因而可搬回同一条 $X$，再对中心作有界平均，得到指定 $X$ 中同样的 (6)。$P$ 可在搬回后最后再乘。
## 回到原波

先说明 (6) 的第一行可换成内紧窗上的一致误差 $O(q^{-3})$，而且在任意指定的更小固定幂上亦可。对 $\omega$ 的足够多消矩输入，原来带 $\ell$ 的向量关于 $t$ 在 $|S|\le q^B$ 上有固定多项式 Lipschitz 常数，用 $|\partial_t(2S\arctan(qt/M))|\le C |S|$ 及 $\sup_x |x\ell(x/L)|\le C L$。取 $B>2d+4$，在余下部分用[角零点 (1)][angular]同调制稿 (2) 的除法，频率 $qt+\xi\asymp q$，因子离单位圆至少 $c q/(q^2+M^2)$，$\widehat{\ell(\cdot/L)}$ 的一次范数有界，故这段一致为任意逆幂小。$W$ 的连续模用 (6) 的 $l=1$ 和一维 Cauchy。于是按很小固定幂宽度对 $t$ 作局部平均，再在 (6) 取足够大的 $K$ 即够。所有常数只需有限阶的 $\omega$ 半范数。

按[调制稿末节](carrier.md)用参数近似单位和相邻补偿档，先保留 $A_0=2^i\le q^{3/4}$，余档的普通范数和为 $O(q^{-3(2j-\delta_+)/4})$。在保留档取频率 $q'=q/A_0$ 和宽度 $L=q'$，质量上端可用 $(q')^{4d}$ 的固定倍。在未伸缩的首项也用 $L=q$。去掉 $\ell$ 的代价至多
$$
  C (q')^{-2}\|\Lambda^2 w\|,
$$
因为 $|1-\ell(x/L)|\le Cx^2/L^2$。对未变的消矩母窗此范数一致有界，首项的参数近似单位也可先按普通范数恢复为指定导数和固定补偿，再用余弦支撑给固定的长度矩。乘 $A_0^{-2j+\delta_+}$ 后求和得 $O(q^{-2+\delta_+})$。近似单位的普通误差仍可为 $O(q^{-3})$，只须在选定宽度后增大其消矩数。

这里给出选择各阶数的次序。给定 $\epsilon$，先取大整数 $l$ 使 $\epsilon(l-1)>C_{4d}+10$。取 $\rho$ 足够小来吸收 (6) 中至 $l$ 阶的 $n^{C_l}$，再定普通误差阶和相应的磁点近似。此时已知所有 $\omega$ 半范数要求，参数近似单位宽度取 $q^{-\rho'}$，令 $\rho'>0$ 足够小使这些半范数增加至多 $q$ 的一次幂。由此在 $[2/5,5/2]$ 得合成波 $\widetilde V$，与所求相位波一致差 $O(q^{-1})$，上确界一致有界，乘内紧截断后 $l$ 阶导数的二次范数至多 $C_l q^{C_{4d}+4}$。用宽度 $q^{-\epsilon}$、积分一、前 $l-1$ 个正阶矩为零的固定光滑紧支核卷积。Taylor 积分余项及 Cauchy 给一致误差 $C_l q^{-\epsilon(l-1/2)+C_{4d}+4}$，各阶导数用该核的一次范数。得到 (1)。

最后 $M>C q^d$ 的尾由 $\|M A_k u\|\lesssim1+|k|$ 给 $O(q^{1-d})$，取 $d\ge2$ 即可。两点取差，去掉酉相位得到 (2)。

## 误差阶

(1) 的 $q^{-1}$ 可换成任意 $q^{-\nu}$，$0<\nu<2j-\delta_+$。质量上端任意固定幂，或完全不限。确实将 $\ell$ 在零点取到 $1+O(x^{2j})$，用紧频偶窗在积分以外消前 $2j-1$ 个矩即可。需要 $\chi(0)=1$ 的地方只用在先前[调制稿](carrier.md)中的恒值片，本页不用，(3) 中两项直接按所选 $\ell$ 读。近似误差改成 $C(q')^{-2j}\|\Lambda^{2j}w\|$，由余弦分片有共同上盖。相邻补偿和至多 $C q^{-2j+\delta_+}$。保留 $A_0\le q^{1-\sigma}$，选 $\sigma>0$ 使 $(1-\sigma)(2j-\delta_+)>\nu$；在 (6) 用 $q'\ge q^\sigma$，将 $d$ 改成充分大的固定倍，预留的普通误差 $O((q')^{-K})$ 和 $l$ 都可预先任意提高。选择 $l$ 使 $\epsilon(l-1)>C_{d/\sigma}+10+\nu$。无上端时取 $d>1+\nu$。此加强不改变 $\epsilon m$，只改变相应常数。

[chirp]: ../../20261211-ising-c4-02-entropy/review/chirp.md
[aperture]: ../../20261211-ising-c4-02-entropy/pencil/aperture.md
[tally]: ../../20261211-ising-c4-02-entropy/pencil/tally.md
[angular]: ../../20261211-ising-c4-02-entropy/front/angular.md
