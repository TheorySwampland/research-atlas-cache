# 两个径向变量与一份较短的长度

本页检验 05 的[预解窗不等式 (2)](../../20261211-ising-c4-05/energy/resolvent.md)、[原点极限 (1)–(5)](../../20261211-ising-c4-05/energy/origin.md)及[预解差导数的符号](sign.md)。构造的是抽象 Hilbert 空间、位置概率和整数角动量标架。它没有原格、真面条件响应、局域磁场或实际切线的解释。下页再检验[剪切预解式](jump.md)。

## 质量与长度

取任意 $a,b>0$，$\delta=a+b<1/4$。本页 $a,b$ 都是无量纲常数。置 $d\rho_c(n)=n^{2c-1}dn$，并以 $\mathcal U_c$ 表 02 的[Gaussian 变换 (3)](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)的加权版本，
$$
     \mathcal U_c:L^2(d\rho_c(n))\longrightarrow L^2(d\rho_c(r)),
       \qquad
     e^{-u n^2}\longmapsto (2u)^{-c}e^{-r^2/(4u)}
                    \quad(u>0).
$$
这里用 $c=a,b,\delta$。等距满射由两端 Gaussian 波的 Gram 核和全体性直接给出。以 $H_c=\mathcal U_c n^2\mathcal U_c^*$ 表示长度侧的非负算子。

取内部空间和质量平方
$$
 \mathcal K=L^2\left(d\rho_a(r)d\rho_b(s)
                                  \frac{2dz}{\pi(1+z^2)}\right),
     \quad r,s,z>0,\qquad \mathcal M^2=H_a\otimes 1+1\otimes H_b ,
$$
最后一因子上恒为单位作用。令 $R=\sqrt{r^2+s^2}$，$C=\tfrac12\mathrm B(a,b)$。单磁嵌入、位置长度为
$$
      Jf=C^{-1/2}(\mathcal U_\delta f)(R),\qquad
              \Lambda=r .
$$
变量 $r^2/R^2$ 在径向分解下有 $\mathrm{Beta}(a,b)$ 概率，故 $J$ 等距。实际把两份长度换回各自质量 $n,p$，$Jf$ 正是 $C^{-1/2}f(\sqrt{n^2+p^2})$，先对 Gaussian 波验证即可。于是 $\mathcal M J=JN$，$N$ 是单磁质量，且
$$
 \boxed{\quad
      A=J^*\Lambda^2J=\frac a\delta\,\mathcal U_\delta^*R^2\mathcal U_\delta
       \quad\text{在参考长度平方域上}.
 \quad}                                                             \tag{1}
$$
参考长度输入支在 $R\le L$，输出必支在 $\Lambda\le L$，另有 $\ker\Lambda=0$。正伸缩交织精确成立。$p$ 是未被 $\Lambda$ 测量的第二份质量，以下保留它，不把 $N$ 换成 $n$。

对 $q>0$、$f_q(N)=(N^2+q)^{-1}$，用[参考 Gaussian 公式](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)叠加，得
$$
 \begin{aligned}
      A f_q&=\frac a\delta(4\delta f_q^2-8N^2 f_q^3),\\
      B(q,N)&=-4a-8\frac b\delta N^2 f_q,\\
      \partial_q B(q,N)&=\frac{8b}{\delta}N^2 f_q^2>0,\qquad
      D(q)=\frac b\delta\int |\partial_N f_q|^2\,d\rho_\delta>0 .
 \end{aligned}                                                       \tag{2}
$$
所以两个欲证的非正号都失效，连点态导数都严格反向。此外
$$
       \|\mathbf1_{\Lambda\le u}J f_q\|\asymp_q u^a \qquad(0<u<1).
                                                                    \tag{3}
$$
确实 $\mathcal U_\delta f_q(R)$ 是正函数，在零处有有限正值，在无穷远由两个指数配方有指数尾。先对 $s$ 积分后，$r\downarrow0$ 在 $r^{2a-1}dr$ 之外的因子有正的有限极限。$a$ 可小于任一预定的 $\lambda\in(0,\delta)$。

## 真实长度形式的对易子

在所给 Hilbert 空间上，$H_c$ 的质量型为
$$
                      \int |u'(r)|^2\,d\rho_c(r).
$$
为明确域，取 $0<c<1$，先在正半轴内部局部绝对连续且函数与导数均在加权二次空间的最大一阶域上定义右端。它稠密且闭，闭性可先在离零紧片上检查。零点有有限迹，因为 $\int_0^1 r^{1-2c}dr<\infty$。Gaussian 波对这一定义域可分部，零端 $r^{2c-1}\partial_r e^{-u r^2}=O(r^{2c})$，无穷端先取截断即可。故相应算子在这些波上为 $-\partial_r^2-(2c-1)r^{-1}\partial_r$，与 $H_c$ 相同。Gaussian 波在 $H_c$ 的算子图稠密，因质量侧在 $(1+n^4)d\rho_c$ 下仍可用 Laplace 唯一性。由自伴性得两者相等。

对实光滑有界剖面 $g$，$g'$ 有界，取内部概率
$$
          \mu=\frac1{1+z^2}\delta_{rz}
                     +\frac{z^2}{1+z^2}\delta_{-r/z}.
$$
其均值为零，方差为 $r^2$。全部剖面算子 $\mu(g)$ 交换，且
$$
 \boxed{\quad
  \frac12[\mu(g),[\mathcal M^2,\mu(h)]]
       =\mu(g'h')-\mu(g')\mu(h').
 \quad}                                                              \tag{4}
$$
按型计算，左端为 $\partial_r\mu(g)\partial_r\mu(h)$，因为没有 $z$ 的导数。第一导数为 $z(g'(rz)-g'(-r/z))/(1+z^2)$，与右端的两点协方差一致。故输入质量型域保持，取实虚线性组合亦可。若加入外位置 $Y$ 与 $-\partial_Y^2$，把两个剖面的参数平移 $Y$，右边改成平移后的 $\mu(g'h')$。在紧支或共同图域上还得到
$$
          [\Lambda^2,[\mathcal M^2,\Lambda^2]]=8\Lambda^2 .
$$
更精确地，对实光滑紧支 $l$，$\frac12[l(\Lambda^2),[\mathcal M^2,l(\Lambda^2)]]=4\Lambda^2 l'(\Lambda^2)^2$ 在质量型域成立。这与 05 的[长度平方余项 (3)](../../20261211-ising-c4-05/energy/virial.md#零端磁源与质量图范数)相同。

按 $z$ 积分，给定 $r$ 的位置密度为
$$
     \frac{2r^3}{\pi(r^2+y^2)^2},\qquad
     A_K=J^*\mu(e^{iKy})J
                 =J^*[(1+|K|r)e^{-|K|r}]J .                        \tag{5}
$$
密度在 $y>0$ 由 $y=rz$ 给出，负端由 $z\mapsto1/z$。Fourier 公式可将 $1/(r^2+y^2)$ 的变换对 $r$ 求导一次，亦见 07 [位置核](../../20261211-ising-c4-07-radial-comparison/global/kernel.md)。于是 $A_K\to0$ 强成立。单个内部谱点的 $\mu$ 仍是两原子概率。它们不落在质心，但**不能**据此把本模型当成满足全部原子限制的实际网。

## 与原点极限相同的整数角标架

下面给出一份同时满足 05 [角频率 (1)](../../20261211-ising-c4-05/boost/spin.md)、[径向稳定 (1)](../../20261211-ising-c4-05/energy/radial.md)及[原点公式 (1)–(4)](../../20261211-ising-c4-05/energy/origin.md)的抽象标架。它未实现[真面梯度的点响应公式](../../20261211-ising-c4-05/boost/spin.md#真面角分解)。

取
$$
       d\omega=d\rho_a(r)d\rho_b(s)
                    \frac{2r^3\,dy}{\pi(r^2+y^2)^2},\qquad
       \mathcal H_0=L^2(d\omega;\ell^2(\mathbb Z)).
$$
把 $Jf$ 同样看成忽略 $y$ 的向量。整数角生成元 $\mathcal J$ 在第 $j$ 格乘 $j$。有光滑实单位向量族 $c(v)\in\ell^2(\mathbb Z)$ 满足
$$
 \begin{gathered}
   c(-v)_j=c(v)_{-j},\quad c(v)=e_0\quad(|v|\le1),\\
   \operatorname{supp} c(v)\subset
             \{|j-v|\le C\sqrt{1+|v|}\},\qquad
          \|c'(v)\|\le C(1+|v|)^{-1/2}.
 \end{gathered}
$$
取非负实偶紧支光滑 $\chi_0$ 在 $[-1,1]$ 为一，按 $j$ 取 $\chi_0((j-v)/(1+v^2)^{1/4})$ 并作二次归一即可得到大端。分母至少为 $c(1+|v|)^{1/4}$，有贡献的格数至多 $C\sqrt{1+|v|}$，固定格的分子导数至多 $C(1+|v|)^{-1/2}$。小端在 $1<|v|<2$ 以偶光滑插值换到 $e_0$ 后再归一，因分量非负，分母有共同正下界。

对平面动量 $\mathbf k$，$t=|\mathbf k|$，置
$$
       W_t f=(Jf)c(ty),\qquad
       W(\mathbf k)=e^{i\arg(\mathbf k)\mathcal J}W_t .
$$
这是等距标架。横反射取 $(y,j)\mapsto(-y,-j)$，保持径向的 $W_t f$。$\mathcal J/t$ 在 $W_t f$ 上的分布由每个 $y$ 处的一份离散概率混合而成，各份当 $t\to\infty$ 弱趋点质量 $\delta_y$。$\|\mathcal J c(ty)\|/t\le C|y|$ 对任意 $t>0$ 成立，因 $t|y|\le1$ 时为零。故对 $\Lambda J f$ 存在的波，
$$
   \lim_{t\to\infty}t^{-2}\|\mathcal J W_t f\|^2
                      =\|\Lambda J f\|^2,\qquad
          \lim_{t\to\infty}\|\partial_t W_t f\|=0.
$$
后式用 $|y|\|c'(ty)\|\le C|y|$ 及逐点消失。对任意固定 $D$，$c((t+d)y)-c(ty)$ 在 $|d|\le D$ 一致逐点趋零，加 $\mathcal J/t$ 后亦然，因为两份向量在所用格上 $|j|/t\le C|y|$，$t>2D$。这给径向稳定的两项。以上结论特别适用于所有 $f_q$。

令 $\widehat H_{T,\chi,q}(\mathbf k)=T^{-1}\chi(\mathbf k/T)W(\mathbf k)f_q$。对任意 Schwartz 包络 $\chi,\eta$，05 原点稿的 (2)–(4) 都成立。为核对，对位置特征函数 $e^{i h\cdot z}$，内积第二槽取 $\mathbf k+h$。令 $\mathbf k=T v$，当 $v\ne0$，半径变化有界，角度变化乘以 $T|v|$ 趋于 $h\cdot e^\perp(v)$。由径向稳定和 $\mathcal J/t$ 的分布收敛，特征函数极限就是
$$
  \int \overline{\chi(v)}\eta(v)\,d^2v
       \int e^{iy h\cdot e^\perp(v)}
                     \langle J f_q,\mu(dy)J f_q\rangle .
$$
包络以 Schwartz 上盖支配。位置二次矩由 Plancherel 给出，包络导数的范数为 $O(T^{-1})$，径向导数趋零，角导数贡献趋于 $\|\chi\|_2^2\|\Lambda J f_q\|^2$，均由上面不随 $t$ 变化的图界支配。二次矩及弱收敛给二次增长的连续位置测试，极化给两份包络。$T^{-1}z\cdot\nabla_z$ 在频率侧为 $-T^{-1}(2+t\partial_t)$，同样由径向导数极限给零。各式不需在频率原点单独定义角度，分布一阶导数可先去掉小圆盘再分部，圆周项有界乘周长而趋零。

因此即使取原点稿指定的正 Gaussian 包络，二次矩下界仍由 (2) 严格违反。要利用真面梯度证明该符号，仍需在上述标架之外使用额外的物理或概率性质。

## 允许正缺口的版本

05 后续[单窗判据 (1)–(3)](../../20261211-ising-c4-05/energy/allowance.md)允许正缺口。本例对那一页的 (2) 仍不能达到任一 $c>0$。为避免字母冲突，取 $q=1$，用 $\ell$ 表该式中待变化的标量。令 $T=N^2/(1+N^2)$，在 $d\omega_1\propto(1+N^2)^{-3}d\rho_\delta$ 下服从 $\mathrm{Beta}(\delta,3-\delta)$ 分布。式 (2) 给
$$
     Z=\frac a\delta(\delta-2T),\qquad
     E T=\delta/3,\qquad E Z=a/3,\qquad
               \operatorname{Var}T=(\delta/3)(1-\delta/3)/4 .
$$
代入该稿 (2) 的左端，在 $\ell=2E T+E Z=(2\delta+a)/3$ 得到 $-c(b/3)^2$。故对每个 $c>0$ 都严格为负。即使把 $a$ 取到任意接近 $\delta$ 而仍保留很小的 $b>0$，这个检验也失效。
