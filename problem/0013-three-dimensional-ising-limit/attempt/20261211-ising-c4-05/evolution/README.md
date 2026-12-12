# 真实底面重权与物理传递

**ising-c4-05 子研究。** [原模型及目标](../ATTEMPT.md)为三维最近邻临界 Ising 的 Comparator C。**C 待证。** 以下均为依赖所引工作稿的候选数学证明。Lacia 已按各篇的假设核对本目录新推导、支撑与换元，未独立审核全部上游，也未经形式化。记 $T$ 为物理层核，$\pi$ 为真层律，$\Gamma_\eta$ 为上半空间给定底面 $\eta$ 的协方差，$D_i$ 为面站正减负的半差。$q_R=g_R^2$ 为轴向磁二点，$\alpha_i(R)$ 为第一层根的侧顶磁振幅。

## 主结果

* [精确标定 (1)–(3)](calibration.md) 给距面 $R$、直径 $O(R)$ 的有界读数，物理传递损失与整面热浴型都等于 $\sum_i E_\pi[\Gamma_\eta(\sigma_{u_i},F)\Gamma_\eta(\sigma_{u_i},G)]$ 的同一模型各自固定正倍数，绝对余项 $O(R^{-1-\delta})$。可沿 $O(R)$ 步法向平移求和。ising-c4-03 的[独立证法](../../20261211-ising-c4-03-even-channel/energy.md)有 $o(R^{-1})$。
* [任意高差 (1)–(5)](height.md) 将一端送到任意高度 $N\ge n$。另一端为高度 $n$ 尺度的有界递增读数。标定误差为 $O(n^{-\delta}q_N/(N g_n))$，由此给磁荷公式及 $J_n(i)\asymp n/(n+|i|)^3$、$\sum_i J_n(i)=1+O(n^{-\delta})$。
* [正梯度 Doob 核 (1)–(4)](doob.md) 在每份初始记录下有统一全变差幂极限，得到平移协变的 Feller 核和一份平稳增量过程。[一步位置 (1)、(2)、(6)–(7)](jump.md) 给 $P_{ij}(\xi,\Omega)\asymp\alpha_j^\xi(1+|i-j|)^2$。按起点任意固定实幂重权平均为三次逆距离。给定位移后新整层相对真实转移的密度及倒数有任意有限阶矩一致上盖。
* [可逆比较链 (1)](reversible.md) 用 $\rho_{2,0}$ 作平稳初态，给所有 $n$ 的位移尾 $\asymp\min(1,n/R)$，路径按时间与空间同倍率缩放后紧。[单步型比较 (1)](comparison.md) 给原 Doob 环境核在 $L^2(\rho_{2,0})$ 上有界，尚未把比较链的多时刻尾传给它。
* [任意时差 (1)–(3)](time.md) 把跨层响应比的所有实次矩化成同一尺度上三项振幅矩之比，给自伴标记二点 $k(j,m)\asymp r q_r$，$r=1+|j|+|m|$。其缩放极限[必保留各向异性](anisotropy.md)。这不是原磁二点。[空间平均损失 (1)](loss.md) 及[两站混差 (1)](mixed.md) 强迫远端磁梯度的两站差均方在固定倍率环上达到三次逆距的平均下盖。
* [无穷远型 (1)–(5)](infinity.md) 将法向通量对远磁窗的二阶内积按原点处的面能量密度标定，得到平移旋转不变的正型 $Q_X$。[逐频下盖 (1)](lower.md) 给 $Q_X(f,f)\asymp\|f\|_{\dot H^{1/2}}^2$，各切线统一。若 $Q_X$ 的分离核写为三个条件二点的乘积 $2P_X$ 减条件三阶平方 $H_X$，则[两项比较 (1)](split.md) 给 $\delta\,2\mathcal Q_{P_X}\le\mathcal Q_{H_X}\le(1-\delta)\,2\mathcal Q_{P_X}$。

## 依赖与续接

| 主题 | 证明位置 | 尚缺 |
| --- | --- | --- |
| 局部重权 | [两段改场](distortion.md) 对任意递增外读数和有界实底场给相对对数混差。[重权极限](tilt.md) 以 ising-c4-03 在 304d91c 的[重权混合](../../20261211-ising-c4-03-even-channel/mixing.md)、[有号端点](../../20261211-ising-c4-03-even-channel/annealed.md)为前提，得到固定根且外端送远的 $\omega_a$，对不同递增读数的响应乘积只留总幂 $a$。[实幂交换](balance.md) 的 $\rho_{a,i}$ 另乘有界正的单站系数。[分离](separation.md) 给不同实数幂间的 Hellinger 亲和度严格幂损失 | 终点尺度本身的律未选定 |
| 物理传递 | [正梯度核](kernel.md) 用有限时间披露，得真层给定相邻层后的统一加权协方差界。[分块](block.md) 和[两站差](hessian.md) 把条件方差换成随机分割的整块更新，[块系数](coefficient.md) 用 $\omega_2$ 校准。[位置轮廓](profile.md) 与[交叉余项](cross.md) 保留任意高差 | 仅在规定的远读数上控制，未得全空间低能算子同一性 |
| 标记 | [连续披露核](reveal.md) 给 $DT=M D$，$M$ 逐项受真层核乘可和幂控制。[相邻层比值](ratio.md) 的集中和[Doob 核](doob.md) 给跨层比值 $Q_{ij}$。[粗糙壁](rough.md) 允许第一层任意钉扎，证明重置核 $K^2\le C K$ 和单站对数振荡，供[核矩与一步位移](jump.md)使用。[整块集中](coarse.md) 允许距底面多层，供[时差矩](time.md)使用 | $P=M Q$、$S$ 与 $J_n$ 是三种对象。另有显式可逆链。尚未把 $J_n$ 识别为 $P$ 的 $n$ 步位置分布，未证明标记过程的伸缩极限唯一 |
| 法向二次型 | [无穷远极限](infinity.md) 用 energy 的[通量正性](../energy/normal.md)、[分离二阶式](../energy/second.md)，以及 03 端的[面片](../../20261211-ising-c4-03-even-channel/plane/slit.md)和[远能量单位](../../20261211-ising-c4-03-even-channel/plane/energy.md)。[频率正则性](frequency.md) 和[外面测试](lower.md) 得逐频下盖。以[混差下盖](mixed.md)和三端归一比的稳定性得[三阶平方](triple.md)，再用 energy 的[融合 (3)](../energy/fusion.md)分别传两项极限 | 只在取差平方积分后比较，未证物理空间核定号。仍未证 $\psi_X(\lambda)/\lambda$ 恒定或整场同律 |

这里与 energy 的引用次序无循环。[无穷远型](infinity.md)只用其真面局部估计、双点核和分离二阶式。其后续[融合](../energy/fusion.md)反过来使用无穷远型，最后[两项比较](split.md)才使用融合。
