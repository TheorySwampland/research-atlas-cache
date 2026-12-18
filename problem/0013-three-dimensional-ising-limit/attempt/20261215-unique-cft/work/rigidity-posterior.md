# 给定整张粗字母时的逆向一步严格收缩

本页从 [07 的有限报告](../../20261211-ising-c4-07-radial-comparison/channel/iteration.md)、[整胞递推](../../20261211-ising-c4-07-radial-comparison/flow/analytic.md)和[解析图表](../../20261211-ising-c4-07-radial-comparison/flow/map.md)的格点条件出发。得到三个结论。

* 在固定图表内，给定全部粗字母后读局部细字母的算子，在指数局域读数模常数的空间上严格收缩。
* 因此有一个解析局部读出 $\ell_q$。附近每个实不动点 $q$ 都有唯一 Gibbs 律，该律等于 $\ell_q$。在[有限阶固定环](rigidity-jet.md)中也满足单点条件方程和精确一步配对。
* 对实际原格段，局部细字母期望与 $\ell_{q_i}$ 的误差至多为一步残差加右端指数尾。这个尾可以直接并入[实际步骤的双曲坐标](rigidity-actual.md)。

原格的逐字母屏蔽、图表解析性及实际分离比较仍按所引稿件为条件。本页不用初级态的分类，不从外加实作用下的临界磁压求导。

## 算子与指数

令 $\nu$ 为平稳细字母律，$q$ 为其条件对数比。粗字母 $B$ 由细字母 $A$ 按[固定大倍率规则 (2)](../../20261211-ising-c4-07-radial-comparison/channel/iteration.md)及[输出校准](../../20261211-ising-c4-07-radial-comparison/flow/gain.md)生成。记图表为 $T$，一次粗化的条件对数比为 $Tq$。写

$$
    (R_q J)(B)=E[J(A)\mid B],\qquad
                  (S_q H)(A)=E[H(B)\mid A] .                       \tag{1}
$$

前者在 $q$ 的实际参考点附近由全指定粗字母的隐藏模型给出，后者对子胞支撑有限的 $H$ 就是有限个报告核的乘积求和。$R_q$ 仅从 $q$ 和校准后的报告规则计算。确实，先固定大盒外细字母，盒内由 $q$ 的条件权乘上粗报告权得隐藏细字母律。用[图表稿的输出识别](../../20261211-ising-c4-07-radial-comparison/flow/map.md)同一证明，把原图表的单个似然比改成任一固定支撑的 $J$，仍由整胞递推消去远边界。对任何实 Gibbs 选择，先给定盒外细字母再混合，就给同一连续条件版本。

取标量读数空间 $\mathcal D_s$，范数为

$$
        \|J\|_s=\inf_{J=\sum_P J_P}
                  \sum_{P\ni0,\ P\text{ 连通}} e^{s|P|}
                                      \|J_P\|_\infty .
$$

常数也可单列，给绝对值范数。令 $\dot{\mathcal D}_s=\mathcal D_s/\mathbb C1$。取固定 $0<s<t$，$t$ 为整胞递推的指数，$s$ 还小于图表的条件比指数。所有指数在选充分大的 $b$ 前固定。对 $q$ 在实际参考点附近的一个复邻域，$R_q1=1$，且

$$
       R_q:\mathcal D_s\longrightarrow\mathcal D_t,\qquad
                      \|R_q\|_{s\to t}\le C                         \tag{2}
$$

是解析算子族。$C$ 可与 $b$ 无关，邻域可依赖固定后的 $b$。事实上细连通支撑 $P$ 在粗胞网只占至多 $C_0(1+|P|/b)$ 个连通胞。由[整胞递推 (4)](../../20261211-ising-c4-07-radial-comparison/flow/analytic.md)估计其隐藏边际，费用至多

$$
         \exp((t+\log B_0)C_0(1+|P|/b))\|J_P\|_\infty,\qquad B_0=e^{1/4}.
$$

取 $b$ 大到 $C_0(t+\log B_0)/b<s/2$ 即可求和。对有限局部读数，实值唯一性和 Cauchy 估计给解析延拓，按上述界在算子范数下逐阶求和。特别在不同分解上所得算子相同。

## 模常数收缩

对实际参考点，证明

$$
                 \lim_{b\to\infty}\|\dot R_q\|_{s\to s}=0           \tag{3}
$$

在固定报告图表的允许参考模型上一致。式中 $q$ 可随 $b$ 变化。先取固定有限支撑、$\|J\|_\infty\le1$ 的 $J$。以 $L=\lfloor b^{1/2}\rfloor$，给定 $Q_L$ 外细字母和整张粗字母。变动 $Q_L$ 内细字母时，粗字母似然的对数总振荡至多

$$
                C b^{\gamma-3}|Q_L|\le C' b^{\gamma-3/2} .
$$

因为每份报告概率有共同正下界，有限窗概率函数 Lipschitz，细字母改变只影响所属粗胞加权和，至多 $C b^{-3}$ 乘增益 $\lambda\le C b^\gamma$。最后用[物理增益区间](../../20261211-ising-c4-07-radial-comparison/flow/gain.md)的固定倍率余量、$a_R\asymp1$、$Z_R\asymp g_R$ 和滑动幂上盖 $\gamma<1$。因此在该盒中删去粗似然，给条件期望的误差至多 $\exp(C'b^{\gamma-3/2})-1$。这一步只比较盒内两组细字母的相对权，盒外无限个公共因子无需相乘。

删去后用[实际细字母的分离比较 (3)](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)，给定盒外的期望与 $\nu(J)$ 差至多 $C_J L^{-a}$，其中常数只依赖固定支撑。混掉盒外细字母，得

$$
              \|R_q J-\nu(J)1\|_\infty\longrightarrow0 .
$$

先在实际联合律下几乎处处成立，再由连续版本和粗字母全支撑得到一致界。对 $\mathcal D_s$ 单位球的所有 $J$，先按 $|P|\le m$ 截断，有限半径部分用上式，其余在一致范数中代价至多 $C e^{-s m}$，故结论一致。由 (2)，这些差在 $\mathcal D_t$ 有界。$\mathcal D_t\hookrightarrow\mathcal D_s$ 紧，因为按 $|P|\le m$ 截断的维数有限，余项的 $\mathcal D_s$ 范数至多常数乘 $e^{-(t-s)m}$。因此差在 $\mathcal D_s$ 也一致趋零。对商空间取范数至多两倍的提升，得到 (3)。

现在固定充分大的 $b$。取 $\theta<1$，缩小实际参考点的复邻域后有 $\|\dot R_q\|_{s\to s}\le\theta$。这里不声称正向条件比图表 $T$ 收缩。逆向读一份局部函数没有正向微分中的 $b^3$ 份平移和。

## 解析读出和实不动点

对 $J\in\mathcal D_s$，$R_q^hJ$ 在商范数中至多 $\theta^h\|\dot J\|_s$。因此

$$
 \|R_q^{h+1}J-R_q^hJ\|_s
     \le \|R_q-1\|\,\theta^h\|\dot J\|_s .
$$

一致求和得到解析线性泛函族 $\ell_q$，$\ell_q(1)=1$，$\ell_q R_q=\ell_q$，且

$$
            \|R_q^hJ-\ell_q(J)1\|_s\le C\theta^h\|\dot J\|_s .     \tag{4}
$$

实 $q$ 时由正条件核知它是字母律的期望。若 $Tq=q$，任一 Gibbs 律 $\mu$ 由报告得到的 $\mu S_q$ 仍是 $q$ 的 Gibbs 律，见[解析图表](../../20261211-ising-c4-07-radial-comparison/flow/map.md)。反复用 (1)，

$$
                     \mu(J)=(\mu S_q^h)(R_q^hJ)\to\ell_q(J).
$$

故全部 Gibbs 律相同。存在性由有限字母和连续相容条件表的有限盒冻结、取弱极限得到。对一般的 $Tq\ne q$，此论证没有把 $\ell_q$ 当作 $q$ 的 Gibbs 律。

## 有限环的条件恒等式

设 $\gamma_q^u$ 为给定第 $u$ 站以外字母、重抽这一站的算子。取 $s$ 足够小，使它对每一固定 $u$ 在 $\mathcal D_s$ 上有界且局部解析。确实重抽概率为有限个指数除以正的有限和，按[图表稿对数前的倒数估计](../../20261211-ising-c4-07-radial-comparison/flow/map.md)先选截断再选小指数即可。将根移到 $u$ 只多一条固定长度的路。所需指数可在选择 $b$ 前固定，因为参考条件比有共同的较强指数界，重抽只涉及单个字母。

写 $w=\pi_b u$ 为 $u$ 所属粗胞。对所有充分近的实 $q$，有算子恒等式

$$
       \gamma_{Tq}^w R_q(1-\gamma_q^u)J=0 .                        \tag{5}
$$

取任一 $q$ 的 Gibbs 律，先条件到粗字母全表，再混掉第 $w$ 胞。余下的粗字母只读 $u$ 外的细字母及私有数，所以给定它们时 $(1-\gamma_q^u)J$ 的期望为零。粗字母的 Gibbs 条件表为 $Tq$，全支撑和连续性使恒等式处处成立。解析性使 (5) 逐阶成立。

令 $q$ 取值在[有限环 (2)](rigidity-jet.md)且 $Tq=q$，即先把各解析式取 Taylor 再取商。由 (5) 归纳，

$$
          \gamma_q^{\pi_b^h u} R_q^h(1-\gamma_q^u)J=0 .
$$

$\pi_b^h u$ 只取有限多个值。对 (4) 在基点用固定阶 Cauchy 界，得到同一极限的逐阶版本。令 $h\to\infty$，便有 $\ell_q\gamma_q^u=\ell_q$。这是有限环上的单点条件方程，不使用该环有序性。

若 $H(B)$ 只读一粗胞 $w$，同一条件法给

$$
       \gamma_{Tq}^w(H\,R_qJ)=\gamma_{Tq}^w R_q(J S_q H).
$$

确实给定其余粗胞和全部细胞，该胞私有数可先平均。在有限环固定点处用 $\ell_q$，再用上述单点条件方程与 $\ell_q R_q=\ell_q$，即有

$$
                   \ell_q(H\,R_qJ)=\ell_q(J\,S_q H).                \tag{6}
$$

对多个不同粗胞的积测试，依次使用单胞式，因报告的私有数条件独立，$S_q$ 对这些积测试可分解。线性延拓到一切有限字母记录。取 $J=1$ 特别得到 $\ell_q S_q H=\ell_q H$。这里没有从有限环的单点条件表断言任意有号泛函唯一，也没有证明变换后任意空间网格上的共形协变。

## 实际段的局部误差

在固定小邻域取实际 $q_l,\ldots,q_m$ 和真实细字母期望 $\nu_i$。记 $r_i=\|Tq_i-q_i\|$，末端用同一公式定义 $r_m$，无需另取一个实际步骤。按 (1)，$\nu_i=\nu_{i+1}R_{q_i}$。记

$$
              e_i=\|\nu_i-\ell_{q_i}\|_{\dot{\mathcal D}_s^*}.
$$

两者在常数上相同。由 $\ell$ 的局部解析与商收缩，

$$
      e_i\le\theta(e_{i+1}+C r_i),\qquad
       e_i\le \theta^{m-i} e_m+
                       C\sum_{j=i}^{m-1}\theta^{j-i}r_j .           \tag{7}
$$

若再用[线性谱](rigidity-spectrum.md)，最后的和可简化为近端残差和右端指数尾。取 $A=DT(0)$，在中心、稳定、不稳定分解中用等价范数使中心稳定块 $\|A_{cs}\|\le1$，不稳定块 $\|A_u^{-1}\|\le\gamma<1$。取 $\max(\gamma,\theta)<\tau<1$。置 $d_i=Tq_i-q_i$。由邻域小，

$$
           d_{i+1}=A d_i+\delta_i,\qquad \|\delta_i\|\le\epsilon r_i
                                \quad(l\le i<m).
$$

前向迭代中心稳定块，反向迭代不稳定块，得

$$
 r_j\le C\left(r_i+\gamma^{m-j}r_m+
              \epsilon\sum_{a=i}^{j-1} r_a
             +\epsilon\sum_{a=j}^{m-1}\gamma^{a+1-j}r_a\right).
$$

乘 $\tau^{j-i}$，从 $i$ 到 $m$ 求和。后两项各由 $C_\tau\epsilon\sum_{a=i}^{m}\tau^{a-i}r_a$ 上盖，分别用 $\tau<1$、$\gamma<\tau$。缩邻域吸收，代回 (7) 得

$$
                 \boxed{\ e_i\le C(r_i+\tau^{m-i}(r_m+e_m)).\ }       \tag{8}
$$

当 $q_m$ 趋向邻域内一枚实不动点，$r_m+e_m\to0$。事实上字母律任一弱极限满足该点的条件方程，故由上文唯一性等于冻结读出。$\mathcal D_s$ 的单位球在一致范数下预紧，故期望在此球上一致收敛。

若[实际步骤 (1)、(7)](rigidity-actual.md)的误差含 (8) 的右端，只须增加一维不稳定坐标 $u_i=\tau^{m-i}(r_m+e_m)$。它恰满足 $u_{i+1}=\tau^{-1}u_i$，不影响其它坐标。右端固定时极限为零，整段都不超过右端，故局部长度推导仍成立。特别对于在 $\mathcal D_s$ 中有共同上盖和逐步 $O(r_i)$ 变化的有限组局部测量 $J_i$，(8) 已给出

$$
 |\nu_{i+1}(J_{i+1})-\nu_i(J_i)|\le C\big(r_i+\tau^{m-i}(r_m+e_m)\big)
$$

由 $\nu_i=\nu_{i+1}R_{q_i}$、(7)–(8) 和 $r_{i+1}\le C r_i$ 即可。

## 尚缺的部分

这给[矩阵传递 (2)](rigidity-pass.md)所需的逐步变化界，只要配对确实由相应局部测量给出。仍须证明标记一步作用与 $DT$ 的相容性、[有限 Ward 差 (4)](rigidity-ward.md)的第一项。冻结读出单独没有建立这些式子。
