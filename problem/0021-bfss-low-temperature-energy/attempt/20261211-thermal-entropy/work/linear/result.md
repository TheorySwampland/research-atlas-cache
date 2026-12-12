# 只需一阶电荷的物理恢复

设 $\mathsf j_p$ 在 $U(p)$ 的中心平凡表示上为 $j_\lambda=\|\lambda\|_1/2$，下文角块含有玻色中心时定义相同。把[第七批](../relative/result.md)所需的 Casimir 期望改为一次电荷期望。$\mathcal C_\lambda\ge p j_\lambda$，反方向没有统一的线性比较。

## 物理嵌入

固定正质量 $m$ 和能量密度上界 $C_0$。取[第七批](../relative/scale.md)的 $\theta/2\le q/p\le2\theta$，$s=\theta^{-1/800}$，$n=p+q$。$q$ 不必整除成时钟格，余数按[辅助块末节](../relative/code.md#不足整格的余数)处理。输入为环境态 $\rho$，$\langle H^{\rm amb}_{p,m}\rangle\le C_0 p^2$，
$$
 z=p^{-2}\langle\mathsf j_p\rangle\le\theta^4.
$$
则在实际物理秩 $n$ 上有态 $\rho'$，当 $p$ 充分大时
$$
 \begin{aligned}
 p^{-2}\big(\langle H_{n,m}\rangle_{\rho'}
                   -\langle H^{\rm amb}_{p,m}\rangle_\rho\big)
          &\le C_m\theta^{1/8000},\\
 p^{-2}\big(S(\rho)-S(\rho')\big)&\le
           C_m\theta^{1/8000}\log(e/\theta).
 \end{aligned}
\tag{1}
$$
常数还依赖 $C_0$。此处及后文起始秩可依赖 $\theta$。若输入使用九个完整 Hermitian 位置，且前三个各满足严格支撑 $\|X_i\|\le R$，输出也可要求这三个位置满足
$$
 \|X_i^{\rm rel}\|\le 2\big(R+C s^{10}+1\big).
\tag{2}
$$
没有要求后六个矩阵的算符范数上界。

**证明。** 先按色群平均，若需要则加中心基态。沿用[相位与选择](../relative/phase.md)，加上独立 $Z_3$ 高斯，再按[终止字的截断](absorption.md#在实际变量上控制终止时间)取好支。所有这些操作保持联合色表示分布或对其乘有界选择权，$\bar j\le2p^2 z$。原 $C$ 块能量增量除以 $p^2$ 为 $O(s^{-1/10})+o_p(1)$，两个 $Z_i$ 的平直导数平方和除以 $p^3$ 至多 $C(\theta+s^2 t^2)+o_p(1)$。选择前 $X,Z_2,Z_3$ 边缘为乘积，选择后被该乘积的两倍支配。这里 $X$ 仅含前三个位置，$t=s^{-170}$ 为相位幅度。

对联合表示取重数空间并作[分列等距](projection.md)。对几乎每个联合样本，在几乎所有坐标点都是等距，不改变乘法势、位置分布。以 $f$ 表示带标签输出，按概率混合。写
$$
 \mathcal T(f)=\|\nabla_C f\|^2+
       \frac1{2\sigma^2}\sum_{i=2,3}\|\nabla_{Z_i}f\|^2,\qquad
 \sigma=s^{-1}.
$$
在[梯度式 (6)](projection.md)中，$C_\theta$ 可取 $C\theta^{-3}$。确实[终止字式 (10)](absorption.md)的证明中 $v\le C s^{347}$，$\|D\|\le C$，$e^{-u\mathcal L}D\ge c b s^{-2}I$。故 $1-\operatorname{Tr}T_{2v}\ge c b^2s^{-4}/v$，$\|\mathcal R(I)\|\le C v^2s^4/b^2\le C\theta^{-3}$。微分和张量估计中这一上界至多一次出现。于是
$$
 \frac{\mathbb E\mathcal T(f)}{2p}
 \le\langle T_p\rangle_{\rm before}
    + C p^2\big(s^2(\theta+s^2t^2)+\theta^{-3}z\big)+o_p(p^2).
\tag{3}
$$
$\langle T_p\rangle_{\rm before}$ 为两次好支后内部的动能。施于重数交织的梯度计算按整个等距交织的张量范数作，不要求单独的重数向量为标量不变量。

下面应用[第七批法向嵌入](../relative/lift.md)。因现在只控制总梯度而未证明 $\nabla_{Z_i}$ 单独很小，需要两处修改。

* 对[管坐标式 (8)](../relative/tube.md)的 $\mathcal D_X(\eta_{pq,1:3})$ 取阈值 $\sigma/s$，半阈值以下为一。失概率上界 $Cs/H_*=Cs^{-3}$，仍被 $a=\max_i\|\eta_i\|$ 的截断损失 $O(s^{-1/2})$ 包含。截断的平方梯度积分与前文相同为 $O_\theta(1+q)$。这是因为在支撑上 $\mathcal D_X$ 的 Lipschitz 常数由标架一、二阶导数给出，阈值只依赖 $\theta$。实际垂直导数和内部水平导数要同时保留。
* 在[原式 (3)](../relative/lift.md#法向波函数)的正交分解中，未标记高斯与 $f(C,Z)$ 的乘积只差常数。故去掉截断乘子后，法向平直梯度平方**恰为** $(2\sigma^2)^{-1}\sum\|\nabla_{Z_i} f\|^2$ 加 $O(p^2q/\sigma^2)$。对内部水平导数，显式的 $C$ 导数平方积分恰为 $\|\nabla_C f\|^2$。额外项仍按原式 (7) 的商微分估计，但此时 $R_Z\le C\sigma^2\mathbb E\mathcal T(f)+C p^2 q$，而 $\|\dot Z_{\rm unscaled}\|\le s^{-1}|A|$，因为有新阈值。故该项平方至多 $C s^{-2}(\sigma^2\mathbb E\mathcal T(f)+p^2 q)$。对轨道水平导数，法向漂移的平方仍至多 $C s^{-1}H_*^{-2}$ 乘总法向梯度平方，费米轨道部分为 $O(n^3/H_*^2)$。其余密度漂移和形算符照旧。

由此，法向与显式内部两个主项按正交和合为 $\mathbb E\mathcal T(f)$，仍有系数一。其余各项取梯度范数三角不等式后的误差至多 $C s^{-1/10}p^3+o_p(p^3)$。势能部分不变。标签维数按[分组式 (7)](projection.md)估计，完整与子密度的熵计算可逐项沿用[截断熵证明](../relative/lift.md#截断熵与去标签)，将其中 $d\bar j$ 换成 $C\bar j\log(e+p^2/\bar j)$。也可对选择后的密度先作随机样本混合，熵不减，标签仍在相同的固定直和空间中。样本满秩及无表面项只须在每个有限秩、每个固定权上成立，平均梯度由 (3) 控制。因 $z\le\theta^4$ 得 (1)。

相位只微分后六位置，其他各步对前三位置只有乘法、色旋转和法向加入。辅助块算符范数至多 $Cs^{10}$，法向支撑 $a\le s^{-1/2}$，去掉总中心至多将算符范数放大两倍。因此有 (2)。

## 软约束的同秩极限

定义
$$
 H^{\langle l\rangle}_{p,m}=H_{p,m}^{\rm amb}+l\mathsf j_p,\qquad
 \pi_p(l)=p^{-2}\log\operatorname{Tr}_{\rm amb}e^{-\beta H^{\langle l\rangle}_{p,m}} .
$$
固定正质量与正紧逆温区间 $I$，
$$
 0\le\limsup_p\sup_{\beta\in I}(\pi_p(l)-p_p)
 \le C_{m,I}\, l^{-1/32000}\log(el)
\tag{4}
$$
对充分大的固定 $l$ 成立。特别地，对**任意** $l_p\to\infty$ 同秩压力差趋零。任意能量 $O(p^2)$、$\bar j=o(p^2)$ 的环境态均可转为相同秩的物理态，能量上升和熵下降分别为 $o(p^2)$。

证明时取源为带罚项 Gibbs，按第七批同样的热迹割线 $\langle H^{\langle l\rangle}\rangle\le C p^2$，故 $z\le C/l$。取 $\theta=(C'/l)^{1/4}$，$C'$ 足够大。为对接[相对秩定理 (1)](../relative/result.md)的比例，可取 $q=\lfloor\theta p\rfloor$，按 $8\theta$ 的参数调用该定理，物理压力在 $p+q$ 与 $p$ 之间只差 $O(\theta^{1/8000}\log(e/\theta))$ 的秩上极限误差。结合 (1) 和 Gibbs 原理即得 (4)。也可在右端扣除源的 $\beta l z$。对一般态取 $\theta$ 趋零的充分慢对角选择，将 (1) 得到的物理态再用[第七批式 (7)](../relative/result.md#一般态的分项比较)恢复至原秩，得分项结论。

## 计数

对固定 $D>0$ 和 $0\le x\le D$，记 $\mathcal N_p^{\langle l\rangle}$ 为带一次罚项的环境累计计数。取 $\theta=(C_D/l)^{1/4}$，在 $l$ 足够大、随后 $p$ 足够大时，
$$
 \mathcal N_p^{\langle l\rangle}(x p^2)
 \le \exp(C_{m,D}\theta^{1/8000}p^2)
        \mathcal N_p^{[\infty]}((x+C_{m,D}\theta^{1/8000})p^2).
\tag{5}
$$
事实上取左侧的均匀谱态有 $j\le\theta^4p^2$ 的硬界，因 $H^{\rm amb}\ge-C_m p^2$。在全部物理构造中，等距、概率混合和选择乘子保持算符上界，归一化倍数至多四。移去载体以 $\max\dim V_\lambda$ 放大算符上界。按[维数估计](projection.md#输出维数)，此放大与全部输出标签的维数乘积之对数至多 $C\theta^4\log(e/\theta)p^2+O_\theta(\log(ep))$，包含所有保留权。回到完整中心的能窗并用 Markov，目标投影的迹至少 $c\theta^{1/8000}$，中心维数仅多项式。故先得秩 $p+q$ 的上界。再按[相对秩式 (1)](../relative/result.md)用 $8\theta$ 将物理计数移回 $p$，得到 (5)。

## 适用范围

$\mathsf j_p$ 是不可约表示的函数，一般不是矩阵场的低次多项式。(4) 相比 Casimir 版允许少数很大的最高权。例子是 $(b,0,\ldots,0,-b)$ 且 $p^{3/2}\ll b\ll p^2$，这时 $j/p^2\to0$ 而 $\mathcal C/p^3$ 发散。以上说明的是约束的强弱关系，没有声称这种权在真实 Gibbs 中占优势。下一步可将一次矩用于[位置截断](clip.md)。
