# 一种格宽的局部非线性读数能否预测另一种格宽的块磁化

固定三维最近邻临界自由态 $\mu$。令 $q_r=G(\lfloor r\rfloor e_1)$，$g_r=\sqrt{q_r}$，$r\ge1$。用[全尺度泡界](../higher/bootstrap.md)、[上幂隙](../rigidity/upper.md)及[任意图样的奇投影](../higher/signed.md)。只需要某个 $1/2<a\le b<3/4$ 使
$$
 c(r/R)^b\le g_R/g_r\le C(r/R)^a\quad(1\le r\le R).                  \tag{1}
$$
记 $\Lambda_s=[0,s)^3\cap\mathbb Z^3$，$B_s(\sigma)=s^{-3}\sum_{\Lambda_s}\sigma_x$，$s$ 为正整数，$\theta_x$ 为以 $x$ 为新原点的平移。下文不改变两份自旋各自的原格律。

## 局部读数中的一个系数

取 $A\ge2$ 固定。$F$ 是只读 $Q_{As}$ 的任意实函数，中心化，$E F^2\le M^2$。还可读相同区域内另加的独立同分布随机数。取
$$
       \ell(F)=\lim_{|y|\to\infty}\frac{E[F\sigma_y]}{G(0,y)},
       \qquad c_s(F)=g_s\ell(F).
$$
[奇投影 (1)–(2)](../higher/signed.md)给出极限与 $|c_s(F)|\le C_A M$。独立随机数先逐个条件积分即可。由轴向及面对角差分或相对 Hölder，固定 $s$ 时 $\ell(B_s)=1$。设
$$
            W=F-c_s(F)B_s/g_s,\qquad W_i=W\circ\theta_{si}.
$$
则对某个固定 $\epsilon>0$，
$$
        |E W_0W_i|\le C_A M^2(1+|i|)^{-2\epsilon}
                                     q_{s(1+|i|)}/q_s .             \tag{2}
$$

证明如下。$\|B_s\|_2\asymp g_s$，所以近处直接用 Cauchy。不妨令 $d=s|i|_\infty$ 很大于 $As$。对两处分别取半径 $d/4$ 的盒，给定两盒内部以外的全部资料。两个读数条件独立。它们各自的条件均值只需本盒边界，且由于 $\ell(W)=0$，逐图样有
$$
        |E[W\mid\text{本盒边界}]|
             \le C_A M(g_d/g_s)(s/d)^\epsilon .
$$
相乘即得 (2)。此处两次经过缓冲，单次估计只有 $g_d/g_s$ 的一次幂。

令 $R=ns$，$f$ 为实 Schwartz 窗，$Z_R(f)=\sum_x f(x/R)\sigma_x/(R^3 g_R)$。取 $\epsilon$ 更小，使 $2b+2\epsilon<3$。由 (2) 求和，
$$
 \left\|\frac{g_s}{n^3g_{ns}}\sum_{i\in\mathbb Z^3} f(i/n)
                 F\circ\theta_{si} - c_s(F) Z_{ns}(f)\right\|_2
               \le C_{A,f} M n^{-\epsilon}.                       \tag{3}
$$
确实，平方后残差部分至多为
$$
 \frac{C_{A,f}M^2}{n^3}\sum_j
 \frac{q_{s(1+|j|)}}{q_{ns}}(1+|j|)^{-2\epsilon}(1+|j|/n)^{-6}.
$$
用 (1) 在 $1+|j|\le n$ 和补集分别求和。把 $f(i/n)$ 换成各格站的 $f(x/(ns))$ 是 $O_f(n^{-1})$ 的均方根误差，用导数的 Schwartz 上盖及原二点正性。定义 $Z_R$ 内紧支窗换 Schwartz 窗也由同一上盖处理。常数对 $s$、局部函数、其值域或所借用的独立随机数分布一致。

## 两层的预测误差

取正整数 $s,t$。允许任意联合律 $(\sigma,\mathcal U,\tau)$，其中 $(\sigma,\mathcal U)$ 服从原格律乘独立随机数，$\tau$ 服从原格律。联合律只需在每个 $i\in\mathbb Z^3$ 同时平移 $(si,si,ti)$ 后保持不变。定义
$$
 e_A(s,t)=\inf \ E\left|
        \frac{B_t(\tau)}{g_t}-F(\sigma,\mathcal U)\right| .          \tag{4}
$$
下确界取遍这些联合律和前一节局部函数。固定 $M\ge\sup_t\|B_t/g_t\|_2$，要求中心化及 $\|F\|_2\le M$。可取条件均值代替任何预测函数，右侧至多增加到两倍，这给出该二阶约束。独立随机数是输入的一部分，可以与 $\tau$ 有关。没有要求联合律是铁磁模型或局部函数逐点生成 $\tau$。

固定参考窗 $\psi\ge0$、$\psi\ne0$，令 $X_R=Z_R/\|Z_R(\psi)\|_2$。对任意固定有限组 Schwartz 窗，记 $d_f$ 为它们的联合分布的 $1$-Wasserstein 距离，向量用坐标绝对值之和。则
$$
 \boxed{\quad d_f(X_{ns},X_{nt})
       \le C_{A,f,\psi,M}
          \left[n^{-\epsilon}+n^b e_A(s,t)\right]^{1/3}.\quad}       \tag{5}
$$
两格宽之比没有先验限制。

证明。沿全部块用相同 $F$，依平稳性把 (4) 的误差乘以 $O_f(g_t/g_{nt})$。用 (3) 得到该次联合律下
$$
 \|Z_{nt}^\tau(f)-\lambda Z_{ns}^{\sigma}(f)\|_1
    \le C_f \big[n^{-\epsilon}+n^b e\big],\quad
 \lambda=c_s(F)\frac{g_t g_{ns}}{g_{nt}g_s},                         \tag{6}
$$
其中 $e$ 为本次的预测误差。两边原来的场在 $\psi$ 上的 $L^1$ 范数均在一个紧正区间内，由二、四阶比较得出。故右侧足够小时 $|\lambda|$ 有统一正上下界。对 $\psi$ 用 $L^1,L^4$ 插值得 $L^2$ 差至多是相同误差的 $1/3$ 次幂乘常数，故可按两边真实标准差换单位。整体负号由翻号对称消去。误差大时直接用两边的一阶上盖，再取下确界即得 (5)。

若 (4) 改为 $L^2$ 误差，则 (6) 直接是 $L^2$ 界，(5) 指数 $1/3$ 可换为 $1$，左侧还可用 $2$-Wasserstein。

## 哪些速度足以处理任意网格

* 若 $\sup_{s,t\ge l}e_A(s,t)\to0$，先固定 $n$ 后把两个大半径调为 $ns,nt$，相对误差趋零。由 (5) 再送 $n$ 至无穷，得到全部网格唯一性。任意实宽 $R$ 与相对变化 $O(v)$ 后的宽度在 $d_f$ 下相差 $O_f(v)$，可先按共同原始单位对窗求导，再比较标准差，无需对 $q$ 的取整求导。
* 即使只比较相邻的二倍和三倍，如果 $e_A(s,2s)\le C s^{-\eta}$，而 $e_A(s,3s)=o(1)$，仍有全部网格唯一性。二倍步对每个大实半径 $R$ 取 $n=\lfloor R^\theta\rfloor$，$s=\lfloor R/n\rfloor$，其中 $\theta b<(1-\theta)\eta$。由 (5) 得 $d_f(X_R,X_{2R})\le C_fR^{-\eta'}$，$\eta'>0$。故沿 $2^j R$ 有极限，误差对 $1\le R\le 6$ 一致。三倍步先固定 $n$ 再令其趋大，得 $d_f(X_R,X_{3R})\to0$。二倍步极限关于 $\log R$ 连续，有周期 $\log 2,\log 3$，故常值。全部实半径可写成 $2^j R$、$R\in[1,2]$，一致性给出全极限。各窗联合分布决定场律，一致偶矩上盖给出全部混合矩收敛。
* 若两个步长均只给 $o(1)$，每条切线仍同时具有两个伸缩对称性，归一化伸缩连续性补为全部正实数。此时同一切线的方差换算是连续乘法函数，得到单个幂指数。上述推理不保证不同切线有同一个指数或同一律。

后两项实际上只须 (4) 的大尺度误差能由少量微观数据上盖。若存在一个平稳的从 $\sigma,\mathcal U$ 到 $\tau$ 的局部随机编码，输出第 $i$ 站只需读取输入在 $\lambda i$ 周围随机半径 $\mathcal R_i$ 内的资料，$\lambda=2$ 或 $3$，且截断时能由所读资料判别是否已决定输出，逐站截断、再在 $s$ 盒求平均并改用条件均值，就有
$$
          e_A(\lambda s,s)\le C\,\Pr(\mathcal R_0>s)/g_s .          \tag{7}
$$
式 (5) 对 $s,t$ 对调也成立，故二倍步只须 $\Pr(\mathcal R_0>s)\le C s^{-\eta} g_s$，三倍步只须 $o(g_s)$。这两个编码可以不同。

## 独立随机数的限制

若只用独立随机数，则不能在 (7) 中跨过 $g_s$。在这种情形 (3) 的系数恒为零。若存在任意一列 $s$ 使单用独立随机数的误差趋零，(6) 在 $\psi$ 上将推出 $\limsup_{s}\|Z_{ns}^\tau(\psi)\|_1\le C n^{-\epsilon}$，取 $n$ 充分大矛盾。由此得到对任意编码、所有大 $s$ 的下界 $\Pr(\mathcal R_0>s)\ge c g_s$。甚至允许不同 $s$ 采用不同的编码。这里给出了临界输入必须贡献的阶，尚未构造保留该阶信息的跨格宽编码。
