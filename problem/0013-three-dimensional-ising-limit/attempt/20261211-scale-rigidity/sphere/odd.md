# 横动量奇部与反向波

沿用[横向反演 (1)–(6)](transverse.md)的全部记号与候选前提。以下给 t16x 的局域化和 12 的球面积分留一份共同的收敛上盖。输入 $v$ 在正质量部分，实验室角为零，取在一根轴 $Q\le\lambda$ 即可，内部绝对静止自旋 $n=|j|$ 无上限。

## 奇部

记 $\xi=E-zM^2$，$\xi_\pm=\xi\pm\sqrt{\xi^2-(E^2-M^2)}$，
$$
   U_{n-1}=\sum_{a=0}^{n-1}\xi_+^a\xi_-^{n-1-a},\qquad U_{-1}=0,
       \qquad H_z(E)_j=-i\,\operatorname{sgn}(j)\,zM U_{n-1}F_j(E).
$$
于是 $U_0=1,\ U_1=2\xi$，其后与 $D_n$ 同一递推。设 $z=1/(2b)$，
$$
     v(b,k)=G_z(E)+k H_z(E),\qquad
                   E=b+(k^2+M^2)/(4b).
$$
确实两根可按相应顺序取为 $\xi\pm i z M k$，两幂的差商给 $U_{n-1}$。记 $G_{0,z}=G_z,\ G_{1,z}=H_z$，置
$$
    w_{\epsilon,l,q}=[z^l E^q]G_{\epsilon,z}(E)
                 \qquad(\epsilon=0,1,\quad l,q\ge0).
$$
则对[反演稿](transverse.md)中的每枚偶 Gevrey 质量窗 $\chi$，半径为 $r$，
$$
   \boxed{\quad
       \mathbf1_{\Lambda>r}\chi(M)w_{\epsilon,l,q}=0,\qquad
       (w_{\epsilon,l,q})_j=0\ \text{若 }l>n\text{ 或 } l<\epsilon .
      \quad}                                                        \tag{1}
$$
下面也将取 $w_{\epsilon,l,q}$ 的内部楔反酉共轭。其满足同一支撑，因内部共轭保 $M,\Lambda$，共轭窗仍许可。

对奇部证明。取
$$
         u(b,k)=\frac{v(b,k)-v(b,-k)}{2k}.
$$
在固定 $b$ 上，分子除二的横坐标 Fourier 逆像为奇函数，支在 $|Y|\le\sqrt{\lambda/b}$，且支在 $\Lambda\le\sqrt{\lambda/b}$。对 $Y$ 取从负无穷起的原函数乘相应单位相位仍有这两份支撑，因为全积分零。它在二次空间的范数至多 $2\sqrt{\lambda/b}\|v(b,\cdot)\|_2$，而且变换回去就是 $u$。因此该偶波满足反演稿 (5) 左侧所需的 $Y,\Lambda$ 两份上盖。这里取原函数没有先做质量或角截断。

逐质量逐自旋，$u(b,k)=H_z(E)$。对 $H_z$ 作未移位 $\mathcal A_0$ 仍有 $h\le\lambda$ 支撑与反演稿 (4)。确实 $|z|\le1/(1+M)$ 时 $|z|M\le1$，$E\le2(1+M)$ 时 $U_{n-1}$ 的上盖只再付 $n$，由阶乘吸收。其余 $E$ 上若 $n\le C_0\sqrt{\lambda E}$，与 $f_j$ 比较的因子至多
$$
                \frac{Cn}{E}\exp(Cn\sqrt{(1+M)/E}) .
$$
若 $n>C_0\sqrt{\lambda E}$，逐阶多付 $n$ 仍可被指数尾吸收。对每个固定 $M,j,z$ 的整性及平方可积性同理。于是反演稿 (5)–(6) 逐式适用，把左边的 $Z_b$ 改为从 $u$ 得到者。仍沿该稿同一 $b\to\infty$ 列，额外的 $b^{-1/2}$ 无害。得 (1)。

## 真壳上两端共同收敛

在正壳量 $E\ge M>0,\ b>0,\ k\in\mathbb R$，记
$$
       T_{\epsilon,l,q}= k^\epsilon(2b)^{-l} E^q w_{\epsilon,l,q}.
$$
对每个 $M,j$ 有以下逐重数范数估计，
$$
 \boxed{\quad
    \sum_{\epsilon,l,q}2^{\epsilon+l+q}
             \|(T_{\epsilon,l,q})_j\|
       \le C_\lambda e^{C_\lambda\sqrt E}
               \frac{(C_\lambda E)^n}{(2n)!}
                                 \|f_j\|_{L^2_E(M,\infty)} .
       \quad}                                                       \tag{2}
$$
事实上 $M^2/(2b)\le2E,\ |k|M/(2b)\le E$。在递推式中以 $2|z|,2E$ 代入各单项的绝对值之和，$\xi$ 至多 $6E$，$E^2-M^2$ 至多 $5E^2$。故 $D_n$ 至多 $(CE)^n$，$U_{n-1}$ 至多 $(CE)^{n-1}$，另有的 $2|k|\cdot 2|z|M$ 至多 $4E$。$F_j$ 用反演稿 (3) 在 $|E'|=4E$ 上作 Cauchy 估计，得 (2)。这也证明每个 $w_{\epsilon,l,q}$ 所含的显式质量幂至少为 $M^{2l-\epsilon}$，指除去 $F_j$ 的 Taylor 系数后。无须把此幂作为逆乘子作用于向量。

令 $f$ 为空间时间共同紧支测试，$|\widehat f(\pm p)|\le C_f\exp(-c_f E^\alpha)$ 于正壳，$\alpha>1/2$。则对任意 $d\ge0$，
$$
       \sum_{\epsilon,l,q}
       \|(1+E)^d\widehat f(p) T_{\epsilon,l,q}\|_{\mathcal H_+}
                          \le C_{\lambda,d,f}\|v\| .                 \tag{3}
$$
在 (2) 中以 $\exp(C_\lambda\sqrt E)$ 吸收阶乘项，逐项保留 $2^{-\epsilon-l-q}$，外测度变为 $dE\,d\phi$，再对静止自旋和质量积平方即可。若每项改乘一致有界、趋一的质量窗 $\chi(\delta M)$ 及 $[b/(b\pm i\delta)]^{l+1}$，同一上盖在撤窗时给强收敛。对每个固定项，后一个替换把 $b^{-l}$ 化为 $b/(b\pm i\delta)^{l+1}$，两种符号分别给两侧的纵向原函数。

## 反向的符号

记 $\mathfrak j$ 为适配标架内部右楔反酉，物理右楔反酉则为 $\mathfrak j$ 配 $k\mapsto-k$。$\mathfrak j$ 保 $S=j$ 的有号行，因空间反射反转角度，同时反线性也反转角频符号。反向波按 $b,k$ 两者同时变号再作内部共轭，
$$
 \boxed{\begin{aligned}
      v^\sharp(b,k)
           &=\sum_{\epsilon,l,q}(-1)^{\epsilon+l+q}
                                      \mathfrak j T_{\epsilon,l,q},\\
      v^\sharp_j(b,k)
           &=\left(E-\frac{M^2}{2b}
                -i\,\operatorname{sgn}(j)\frac{Mk}{2b}\right)^n
                         (-1)^n\mathfrak j F_j(-E).
 \end{aligned}}                                                     \tag{4}
$$
第二式直接将 $(-b,-k)$ 代入[适配振幅](transverse.md#适配标架和统一增长)后共轭。右侧的 $\mathfrak j$ 只作用于 $F_j(-E)$。其标架多项式与原波完全相同，所以仍有实验室角零。此处的符号是半圈反向，即 $E\mapsto-E$，并非只对正能量振幅取复共轭。$(1+E)^d\widehat{\bar f}(p)v^\sharp$ 由 (3) 有界，未涂抹的 $v^\sharp$ 未必是普通向量。这些计算为两侧使用同一图向量提供符号和收敛，不单独推出普通范数下的盘局域性。
