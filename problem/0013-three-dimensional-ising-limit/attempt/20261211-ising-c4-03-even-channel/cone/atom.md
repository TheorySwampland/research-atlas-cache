# 固定迹母波在任意份额测度上的投影

ising-max-03，Lacia。用[双副本 (1)–(3)](fiber.md)（`be4d40bf`）、[窄窗交换 (1)–(4)](cool.md)、[阻尼磁点 (1)–(5)](normaltest.md)、[固定截断](trace.md)、[读数](read.md)、[消相位 (1)–(3)](erase.md)（后三者 `fbc2e135`）及它们的候选前件。常数和 $d(y,z,\tau)$ 用消相位稿的 $4\pi$ 规范。取该稿选择的同一固定母波、换单位及中心列，$\lambda$ 仍允许零。

## 结论

在任意固定内紧段取光滑窗 $f_i$，$\|f_i\|_2\le C,\ h_i^2\|f_i'\|_2\to_\omega0$。设
$$
          f_i\rightharpoonup_\omega f\text{ 于 }L^2(d\tau),\qquad
                  |f_i|^2d\tau\Rightarrow_\omega d\mu .
$$
$h_i$ 是原几何小参数，$I_f$ 记整列对应的等距。用 $D_\tau=\tau(1-\tau)$，
$$
              c_0(\tau)=-4\pi\lambda D_\tau^{3/4}
                                 d(c_{1,*},c_{2,*},\tau).
$$
则
$$
 \boxed{\begin{aligned}
       (I_f^*\mathcal Z)_X
            &= F(b)c_f(\tau)Z_*^\circ\otimes Z_*^\circ ,\\
       c_f(\tau)\,d\mu(\tau)&=c_0(\tau)\overline{f(\tau)}\,d\tau ,\\
                       I_f^*(1-P)z &=0 .
 \end{aligned}}                                                     \tag{1}
$$
前两式按有限长度窗和质心坐标读。特别若 $f_i$ 弱零，包括 $\mu$ 集中于任意零 Lebesgue 测度集，则 $I_f^*z=0$。令 $\mathcal E_2$ 为所有上述 $I_f$ 的像的闭线性张成。则
$$
        \boxed{\qquad \Pi_{\mathcal E_2} z = P z = I I^* z .\qquad} \tag{2}
$$
同式对 $\mathcal Z$ 的任一紧窗成立。本端[有界乘子稿](span.md)的 $\mathcal E$ 包含在 $\mathcal E_2$，单点底测度给严格扩张。尚未证明 $\mathcal E_2$ 穷尽全部亚半阶调和方向。

## 在测度底上复原系数

由双副本稿 (1)，$\mathcal Z$ 的有限窗经 $I_f^*$ 相容，满足同一局部余弦方程与真实增长上盖。单份翻号的乘积与总翻号交织，在构造时先对每个局域元取确定翻号的两部即可，所有份额窗保翻号。总推进与 $F$ 的分离式同样传入。于是读数稿 (2) 证明，包括两质心零 Fourier 和奇奇正交项的低质量估计，逐字适用于底测度 $d\mu$。所需两份额离零由内紧段和 $F$ 的正紧支给出。两份 $\Lambda$ 上的有界截断及低频误差是逐纤维算子范数界。取积分时无需 $\mu$ 绝对连续。这得到 (1) 第一行，$c_f\in L^2(d\mu)$。

取阻尼磁点稿的 $\Psi_i$，两个横测试各积分一，$G_i=f_i(\tau_i)$。按[读数稿 (3) 前](read.md)，用 $\gamma(U_i)$ 在固定稍大长度窗内截断原列 $u_i$，在两磁点处为一。该窗后的 $v_i=\gamma(U_i)u_i$ 有共同一阶图，由固定母波的 $z_i=e^{-V_i/2}u_i$ 能量上盖和紧窗梯度得到。故
$$
 \lim_\omega\langle u_i,G_i\Psi_i\rangle
    =\lim_{l\downarrow0}\lim_\omega
                    \langle v_i,G_i e^{-l a_i}\Psi_i\rangle .       \tag{3}
$$
左边在原单位也可以直接用图配对。插入 $\gamma$ 只用每个指标上的光滑乘子作用，撤阻尼用窄窗交换稿 (2) 才是共同的估计。

右边先用阻尼磁点稿 (2)。由 $I_f$ 的荷交织，配对的是 $\gamma(U^\otimes) I_f^*\mathcal Z$。乘积内撤掉 $l$ 也允许。具体在总 $b$ 正紧、份额内紧时，每个磁点质量累计平方范数上盖 $C(1+R)^{2\delta_+}$，两个横窗 Fourier 快降，故在两份 $2a^\otimes$ 的总平方根半径 $R$ 内范数至多 $C(1+R)^{2\delta_+}$，对 $\mu$ 积分仍成立。$2\delta_+<1$，足以在负一阶域撤去阻尼。另一槽的图由原列下半连续和 $I_f$ 交织。接着按读数稿 (3) 的两枚单磁余弦截断，有
$$
       \int \bar F(b)\frac{db}{4\pi b}
        \int \frac{\overline{c_f(\tau)}}
                          {4\pi D_\tau^{3/4}}\,
           \theta_1((1-\tau)b)\theta_2(\tau b)\,d\mu(\tau) .        \tag{4}
$$
此式即 (3) 的右边。

反之在 (3) 左边，消相位稿 (3) 的原单位精确式仍成立。乘子在**第二**槽，故出现 $f_i$ 而非 $\bar f_i$。把两横中心替为极限值的误差仍趋零，因 $f_i$ 的一次范数有共同上盖。弱收敛后恰得 (4) 把 $\overline{c_f}\,d\mu$ 换成 $\overline{c_0}f\,d\tau$。两纵频窗 $\theta_j$ 可独立任选，张量测试分离正紧矩形上的测度，且 $F$ 非零，故得 (1) 第二行。

## 与通常双副本比较

由弱下半连续 $|f|^2d\tau\le d\mu$，故乘 $f$ 给有界映射 $M_f:\mathcal D_\mu\to\mathcal D_{d\tau}$。在普通双副本与给定份额副本之间有 $I^*I_f=M_f$（在两非真空份读取）。确实在双副本稿的阻尼表上把联合密度稿 (3) 中一槽的变化窗换成内段上恒一的固定窗，另一槽用 $f_i$。弱收敛给所写等式，稠密性延拓。由 (1) 前两行，$I_f^*\mathcal Z=M_f^*I^*\mathcal Z$，先按有限窗再乘回 Gaussian，$I_f^*z=I_f^* I I^* z$。而消相位稿给 $II^*z=Pz$，遂得末行。取固定光滑份额窗及其内段穷尽即包含通常强双副本的两正份额部分，故得 (2)。有界乘子稿的窗也满足本页条件，在共同有界时 (2) 型的原列定义延拓到任意强腿；相反有界乘子的闭张成在单点底测度处的份额谱为零。
