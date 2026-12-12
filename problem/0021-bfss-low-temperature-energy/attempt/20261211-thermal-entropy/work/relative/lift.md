# 真实法向自由度中的嵌入

## 结论

用[尺度约定](scale.md)，$q$ 可含[有限组辅助块末节](code.md#不足整格的余数)的余数，$n=p+q$。正质量 $m$ 及输入常数 $C_0$ 固定。给定任何秩 $p$ 的环境态 $\rho$，
$$
 \operatorname{Tr}\rho H_{p,m}^{\rm amb}\le C_0 p^2,\qquad
 \operatorname{Tr}\rho\mathcal C_p\le C_0\theta p^3,
\tag{1}
$$
可在秩 $n$ 的物理 singlet 空间上构造态 $\rho'$，满足
$$
 \begin{aligned}
 \operatorname{Tr}\rho' H_{n,m}
   &\le\operatorname{Tr}\rho H_{p,m}^{\rm amb}
          +o_\theta(p^2)+o_p(p^2),\\
 S(\rho')&\ge S(\rho)-o_\theta(p^2)-o_p(p^2).
 \end{aligned}
\tag{2}
$$
误差对所有这样的态一致。约定 $o_\theta+o_p$ 为[转移式 (7)](transfer.md)后的两步极限。头尾都允许九个完整的玻色中心方向，下文先证完整版。要取相对版本，入口添加九个中心振子基态，出口取中心偏迹，文末计入对应误差。费米空间始终为原相对空间。

## 法向波函数

先取色群平均，使用[相位与选择](phase.md)及[表示转移](transfer.md)，得到密度 $\omega$ 及其带标签的波函数 $f(C,Z_2,Z_3)$。以下计算波函数的平方范数都含混态求和。$\omega$ 在 $(C,Z_2,Z_3)$ 的平直空间上，另有原内部费米子以及转移标签。按[有限分割](code.md)对 $f$ 乘 $a_\alpha(X)$，输出置入正交标签 $\alpha$。可始终保留标签间的相干性。各支分别应用[管坐标](tube.md)中 $B^\alpha$ 的构造。

固定一支。令 $\sigma=s^{-1}$，以 $\eta$ 为底点 $D=C\oplus B^\alpha$ 的总法向量。用[管坐标式 (6)](tube.md)的标架 $V$，在其上右矩形的前三个方向标记
$$
 Z=(Z_2,Z_3)=\sigma^{-1}V(X)^*\eta_{pq,1:3}.
$$
故标记部分的上右块为 $\sigma V(X) Z$，再补下左伴随。它在总实度量中的长度为 $\sqrt2\,\sigma |Z|$。未标记部分为正交补，实维至多 $C nq$，因法向量的内部 $pp$ 块为零。在整个法向空间上用归一化高斯波函数
$$
 g_\sigma(\eta)=c\,\exp(-p|\eta|^2/(4\sigma^2)).
$$
在标记坐标下，$g_\sigma^2\,d\eta$ 分解为 $\varphi(Z_2)^2\varphi(Z_3)^2\,dZ$ 乘未标记部分的高斯概率，后者每实坐标方差 $\sigma^2/p$。于是
$$
 u(C,\eta)=a_\alpha(X)\,g_\sigma(\eta)
       \frac{f(C,Z)}{\varphi(Z_2)\varphi(Z_3)}
                \otimes |0\rangle_{\rm ext}
\tag{3}
$$
在每个 $C$ 的法向积分中为等距嵌入乘 $a_\alpha$。这里 $|0\rangle_{\rm ext}$ 是从 $\mathfrak{sl}_p$ 的正交补取的八种复费米子真空，取内部模在前的外代数顺序。该真空在 $U(p)\times U(1)$ 下不变，且色生成元无正规序常数。$f$ 的联合不变性及 $V$ 的协变性精确给出 (3) 所需的剩余群等变性。

## 两个支撑条件

设 $a=\max_i\|\eta_i\|$，$D_1=\mathcal D_X(\eta_{pq,1:3})$ 如[管坐标式 (8)](tube.md)。乘实 Lipschitz 截断 $\chi$，在
$$
 a\le s^{-1/2}/2,\qquad D_1\le1/2
$$
同时成立时为一，任一量到达两倍阈值时为零。可取两个标量分段线性函数的乘积。两条件在剩余群下不变。第一条件保证支撑在单射管内，并有 $\|S_\eta\|\le C s^{-1/2}/H_*$，$H_*=s^4$。令 $\delta$ 为各支加总的模方损失，则
$$
 \delta\le C s^{-1/2}.
\tag{4}
$$
确实将 $\eta$ 分为标记与未标记部分，$a,D_1$ 各自次可加。未标记部分在给定 $C,Z$ 后为等方差高斯投影，故 (8) 适用，一阶矩上界分别为 $C\sigma,C\sigma/H_*$。对标记部分，$V,dV$ 只依赖 $X$。先对 $Y$ 积分用[转移式 (10)](transfer.md)的高斯支配，再用同一估计，最后以 $\sum a_\alpha^2=1$ 求和。Markov 不等式给 (4)。此处没有要求在固定九元组后 $Z_2$ 仍为高斯。

截断在法向平直和底部水平度量下的梯度范数之和至多 $C_\theta(1+|\eta|)$。对 $a$ 用随动标架的 [式 (5)](tube.md)，对 $D_1$ 取单位 $H$ 上确界前应用 [式 (6)](tube.md) 的一、二阶微分界，常数与维数无关。与其中一因子的微分相乘时另一因子已截断，故只需在上述小管内计算。相应 IMS 型梯度平方积分为 $O_\theta(1+q)$，因为由高斯支配与未标记高斯有
$$
 \sum_\alpha\int |\eta|^2 |u(C,\eta)|^2\,dC\,d\eta\le C\sigma^2 q .
\tag{5}
$$

令 $\mathcal J,c_{p,q}$ 如[管坐标式 (3)](tube.md)。对 $U(D+\eta)U^*$ 赋值
$$
  (c_{p,q}\mathcal J)^{-1/2}\,\rho_F(U)\,(\chi u)(C,\eta),
\tag{6}
$$
管外延零，$\rho_F$ 为秩 $n$ 全相对费米模块的酉作用。由最近点唯一性和剩余等变性，这是良定义的真正 singlet。不同 $\alpha$ 的管内像可以相交，各自在正交标签中。设合成的线性收缩为 $\mathcal K$，在联合 $U(p)$ 和右标量共同不变子空间的正交补上作零延拓，则未归一化输出密度 $\omega'=\mathcal K\omega\mathcal K^*$ 满足 $\operatorname{Tr}\omega'=1-\delta$。

## 动能

给出完整梯度预算。在法向加法前的平直法向和水平底度量下，由[管坐标式 (2)–(4)](tube.md)，乘 (6) 中的体积半密度要在梯度中加入 $-\frac12 d\log\mathcal J$，其平方范数积分至多 $C n^3/H_*^2$。水平总向量还需乘 $(I-S_\eta)^{-1}$，代价因子 $1+O(s^{-1/2}/H_*)$。以下计算先不含这两项。

首先记
$$
 R_Z=\int |\varphi(Z_2)\varphi(Z_3)|^2
     \left|\nabla_Z\frac{f}{\varphi(Z_2)\varphi(Z_3)}\right|^2\,dC\,dZ .
$$
由[转移式 (7)、(10)](transfer.md)，高斯分母微分只需加 $p^2\langle|Z|^2\rangle=O(p^2q)$，所以
$$
 R_Z\le p^3\big[C(\theta d^2+s^2t^2)+o_p(1)\big],
 \qquad
 \sigma^{-2} R_Z=o_\theta(p^3)+o_p(p^3).
\tag{7}
$$
因 $d=O(s^{347}),\ t=s^{-170},\ \theta s^{696}\to0$。$\theta$ 在 $p\to\infty$ 时固定，故 $o_p(1)$ 乘固定的 $s^2$ 仍然允许。

* 垂直微分。对 $g_\sigma$ 的梯度平方积分由 (5) 至多 $C p^2 q/\sigma^2$。对商的梯度用 (7)，代价至多 $C\sigma^{-2}R_Z$。对 $\chi$ 的梯度如前所计。合计 $o_\theta(p^3)+o_p(p^3)$。
* 内部水平微分。令内部变化为 $A$，法向量平行移动时 $\dot\eta=-S_\eta A$ 为切向量。因此 $\dot g_\sigma=0$，$V^*\dot\eta_{pq,1:3}=0$。后式因 $V(W^2)$ 补零后的跨块是法向量，实正交性可同时检验 $z$ 和 $\mathrm i z$。于是
  $$
    \dot Z=\sigma^{-1}(dV[A_{1:3}])^*\eta_{pq,1:3}.
  $$
  右边在 $\chi$ 支撑上作为实 HS 映射的范数至多 $\sigma^{-1}$。作用于商的 $Z$ 导数，再对所有内部方向平方求和，至多花 $\sigma^{-2}R_Z$。这是把标量或 Hilbert 值微分与一个有界映射复合的 HS 估计。对显式 $C$ 导数，去掉 $\chi$ 后由 (3) 的等距性和 $\sum a_\alpha^2=1$，其平方积分正是 $\|\nabla_C f\|^2$。分割的导数单独至多 $C s^{-8}$。这一步保留了原动能的系数。
* 轨道水平微分。令 $\xi=O_DK$，在随动标架下用[管坐标式 (5)](tube.md)，含 $U$ 的物理导数为
  $$
    \rho_{F*}(K)(\chi u)-d_\eta(\chi u)[P_N[K,\eta]].
  $$
  $C$ 在此变化下固定。第二项的映射范数由 $\|K\|_2\le|\xi|/H_*$ 至多 $6a/H_*$ 乘垂直微分，故平方和可由垂直部分控制。对第一项可把求和扩大到整个 $\mathfrak{su}(n)$，付 $H_*^{-2}$。在 $\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n)$ 上，每个最高权为环面的占据权，任一分量绝对值至多 $8(n-1)$，直接代入 Casimir 公式得总平方和至多 $C n^3$。故物理费米子的角动能梯度预算为 $C n^3/H_*^2$。

用梯度的 $L^2$ 范数三角不等式，原项为 $O(p^{3/2})$，以上一切新增项的平方总量均为 $o_\theta(p^3)+o_p(p^3)$。由 $n\ge p$，在实际平直矩阵空间中得到
$$
 \operatorname{Tr}\omega' T_n\le
 \operatorname{Tr}\omega T_p+o_\theta(p^2)+o_p(p^2).
\tag{8}
$$
本证明对 $Z_3$ 只用平直微分，没有对 $X_3$ 加权的假设。

## 相互作用势

在块代表元处计算即可。所有 (6) 中的标量乘法均不作用于费米子。原 $pp$ 块的费米作用恰好为 $F_p(C)$，因 $\mathfrak{su}(p)$ 自身封闭且辅助与跨块坐标在它上的伴随压缩为零。凡含一个外部费米子的项在真空上均值为零，含两个的项色收缩给 $\delta_{ab}$，与反对称结构常数相乘为零。故 Yukawa 期望精确为保留分支的 $F_p(C)$ 期望，无附加项。

写 $D_i+\eta_i=C_i\oplus0+R_i$。支撑上 $\|B_i\|\le C s^{10}$，$\|\eta_i\|\le s^{-1/2}$，$\operatorname{rank}R_i\le2q$。质量平方范数的增量至多 $C q s^{20}$。对易子与纯内部对易子之差的总 HS 平方至多
$$
 C\big(s^{-1}|C|^2+q s^{40}\big),
$$
因纯辅助块与内部乘积为零，混合项只须用 $\eta_i$ 的算符范数。在 $\omega$ 下 $\langle |C|^2\rangle\le Cp$，内部对易子平方和均值 $O(p)$，由固定质量强制性及 (7) 前的能量结论可得。将截断因子以一控制，交叉项用 Cauchy–Schwarz，四次势附加总代价为 $o_\theta(p^2)+o_p(p^2)$。纯内部质量项与四次项系数由 $p$ 换成 $n$ 至多增加 $O(\theta p^2)$。最后，若要在保留的内部总势上去掉 $\chi^2$，用
$$
 V_p+m^2 W_p+F_p\ \ge\ -C_m p^2 I .
$$
该下界逐点成立，因 $\|F_p(C)\|\le C p^{3/2}|C|$。由 (4) 最多损失 $C_m\delta p^2$。这保证即使被截部分有负费米势，仍有
$$
 \operatorname{Tr}\omega'H_{n,m}\le
       \operatorname{Tr}\omega H_{p,m}^{\rm amb}
              +o_\theta(p^2)+o_p(p^2).
\tag{9}
$$
因此对 $\omega'$ 归一化仍得 (2) 第一式。

所用形式计算可先在有限标签、紧支光滑局部截面上验证。实际的标量截断为 Lipschitz，按 Sobolev 链式法则处理。分支支撑的底部隙和管半径都与所用开集边界有严格余量，故每个紧集内可延零。全局由 (8)、(9) 的可积性，用递增的径向截断和局部光滑逼近得到形式域成员资格，最后可按紧群平均回等变函数。标签直和及谱分解按正的梯度与平移下界后的势能求和，故对无限维输入不需有限最高权假设。

## 截断熵与去标签

在输入 $\omega$ 所在的带标签空间令
$$
 R=\omega^{1/2}(I-\mathcal K^*\mathcal K)\omega^{1/2},
 \qquad 0\le R\le\omega,\qquad\operatorname{Tr}R=\delta.
$$
$\omega-R$ 与 $\omega'$ 的非零谱相同。对未归一化熵同样记 $S(A)=-\operatorname{Tr}A\log A$。有
$$
 S(\omega)\le S(R)+S(\omega-R)=S(R)+S(\omega').
\tag{10}
$$
例如对两正项之和作平方根列映射，再作对角块压缩，压缩前非零谱等于该和的谱，压缩不减熵。不能只用迹范数接近控制无限维熵差，故需估计 $R$ 的熵。

$R\le\omega$ 保证内部、两个标记矩阵的总振子占据数期望至多 $C p^2$，振子取频率一、质量参数 $p$。这是由 (7)、[转移式 (7)、(10)](transfer.md) 及强制性得到。内部费米空间的对数维数为 $O(p^2)$。在 $\delta>0$ 时对 $R/\delta$ 用次可加性，振子及费米部分对 $S(R)$ 的贡献至多
$$
 C p^2\delta\log(e/\delta)-\delta\log\delta .
$$
标签部分用[转移式 (8)–(9)](transfer.md)的同一配分和维数估计。具体地 $R$ 中 $j_\lambda$ 的未归一化期望 $\le C\theta p^2$，故对 $R/\delta$ 用 Jensen 后再乘 $\delta$，各维数上界中只把 $\log(e(1+a/\bar j))$ 改为 $\log(e(1+a\delta/\bar j))$，其中 $\bar j=\operatorname{Tr} R j_\lambda$，取零时按极限解释。离散 $j$ 熵乘 $\delta$ 也不超过 $O(\log(ep))$。因此标签贡献 $\le C\theta p^2(1+|\log\theta|+d)+O(\log(ep))$。结合 (4)，$S(R)=o_\theta(p^2)+o_p(p^2)$。

归一化的 $\omega'/(1-\delta)$ 之熵为 $S(\omega')/(1-\delta)+\log(1-\delta)$，由 (10) 仍保留 $S(\omega)-o_\theta(p^2)-o_p(p^2)$。舍去所有标签时按次可加性再损失至多 [转移式 (9)](transfer.md) 的常数倍加 $L\log2$，因为各 $\lambda$ 的质量至多放大两倍。转移前的载体损失以及好支熵损失已分别在[转移](transfer.md)和[相位](phase.md)中估计。因各分量均为真正的 singlet，去标签后是同一物理空间上的密度。这给 (2) 第二式。

最后，九个玻色中心方向在秩 $j$ 的 Hamiltonian 中只形成九个频率 $m$、质量参数 $j$ 的独立振子，无费米中心。入口基态能为 $9m/2$。出口中心能非负，按物理相对 Hamiltonian 的下界和总能量上界至多 $C_m n^2$，故中心边缘态的熵至多 $O_m(\log(en))$。取其偏迹后仍有 (2)，回到题目所定的相对模型。
