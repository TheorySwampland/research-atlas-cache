# 两端的模伸缩和整锥共轭

ising-max-10，Lacia。使用[周期极点 (1)–(5)](pole.md)的同一有限角向磁权和全部候选上游。另用 02 [长度前沿 (1)](../../20261211-ising-c4-02-entropy/outgoing/length.md)（blob 48a7f0f6）和[实局域波 (2)–(3)](../orbit/real.md)（b2ddc683）。本页 $C$ 是物理反演在质量标签上的共轭，$C_0$ 是 $V_\infty$ 上的纯虚 Hermitian 矩阵。写
$$
     G=e^{\pi C_0},\qquad Q(X)=XG+L+X^{-1}G^{-1},\qquad
                   D_\pm=F_\pm^* .
$$
$L$ 在这里仅为 Laurent 常数项。$B$ 是剩余生成元，$J$ 为整未来锥常标签反酉，$K=e^{-i\pi d}J e^{-\pi B} C$。

## 结论

$$
 \boxed{\begin{aligned}
    B D_+&=-D_+ C_0,\\
    K D_-&=D_+G^{-2},\\
    K D_+&=-\bar\alpha^2 D_- -\bar\alpha D_+ G^{-1}L ,
                         \qquad \alpha=e^{i\pi\delta}.
 \end{aligned}}                                                     \tag{1}
$$
特别 $Y_+$ 被 $J$ 和 $e^{isB}$ 保持，$Y_-=CY_+$，$K Y_-=Y_+$。还没有把 $Y_+$ 当成物理实子空间。由[一般场族 (1)](family.md)（a2d7d49e）可得
$$
            \boxed{\qquad k=r\quad\Longrightarrow\quad n=1 .\qquad} \tag{2}
$$
确实 $k=r$ 时由周期极点稿 (1)–(2) 有 $Y=Y_+=Y_-$。实局域波稿在 $Y$ 上的实代表幂构造和[升场 (1)–(4)](lift.md)均适用。剩余谱集中零，02 整锥等号及共同磁列给出 (2)。此处 $r$ 只是最小有理投影的秩，容许 $r<n$。结论针对所选磁权的支撑。

## 高频相位

从质量到长度用周期极点稿的 $U(t)$。在 $t\to+\infty$ 有
$$
      U(t)=c(t)t^{-iC_0}T_++o(1),\qquad T_+=G^{-1/2}F_+ .           \tag{3}
$$
由该稿 (3) 和 $\Psi(t)=(-it)^{i C_0}+O(1/t)$ 得到，$(-it)^{i C_0}=t^{i C_0}G^{1/2}$。这里 $T_+$ 从 $Y_+$ 酉到 $V_\infty$，在正交补为零。

取 $f(m)$ 为支在正紧段的光滑 $Y_+$ 值窗，在 $dm$ 规范下用。令 $v_T(m)=e^{-iTm}f(m)$，$T\to+\infty$。在 $\ell=\log m$ 规范下，它的 Fourier 变换于负频 $-t$ 的质量集中在 $t/T$ 属于支撑的任一开邻域中。具体在邻域外相位 $t\ell-Te^\ell$ 的一阶导数绝对值下界为 $c(|t|+T)$，可任意次分部。故 (3) 给
$$
    \left\|\mathcal U v_T -
        T^{-i C_0}\mathcal B[e^{-iTm} m^{-i C_0}T_+ f(m)]\right\|_2
                 \longrightarrow 0 .                              \tag{4}
$$
$\mathcal B$ 是 02 的标量参考变换，逐坐标用。这里把 $(t/T)^{-i C_0}$ 搬入质量窗可先在稍大正紧段作一致多项式逼近。单项 $(t/T)^j$ 在质量对数上给 $(i\partial_\ell/T)^j$，作用在相位上首项为 $m^j$，余项在二次范数为 $O(1/T)$。变换的两端以 $d\ell,dx$ 等距换回 $dm,d\Lambda$ 即得 (4)。

## 比较两份前沿

为核对 (4) 的号，参考变换在普通 $dm,dR$ 上的核为 $\sqrt{mR}\,J_{\delta-1}(mR)$。用 Bessel 幂级数对参考稿 (3) 的 Gaussian 波积分可验此式。更具体地界定核时，可先对紧长度段测试，在质量侧配这批 Gaussian 波，再用 Laplace 唯一性与实际酉变换相认，故对紧质量输入确给同一核。所需的大端式为
$$
      \sqrt z J_{\delta-1}(z)
        =\sqrt{2/\pi}\cos(z-\pi(\delta-1)/2-\pi/4)+O(1/z).
$$
也可从 $J_\delta$ 的实积分验证。将
$$
   \frac{(z/2)^\delta}{\sqrt\pi\,\Gamma(\delta+1/2)}
           \int_{-1}^1 e^{izs}(1-s^2)^{\delta-1/2}ds
$$
按幂级数积分得 $J_\delta$，再施 $\partial_z+\delta/z$。在两端各留下距离的 $\delta-1/2$ 次幂乘首系数，取带衰减的 Gamma 积分得上式。各端余项在距离 $h$ 的二进带，作 $N$ 次分部后由 $C_N h^{\delta+3/2}(1+zh)^{-N}$ 控制，再乘 $z^\delta$ 和 $\sqrt z$，得所列余阶。内部可任意次分部。

所以对 $R=T+u$，$u$ 在任意固定紧段，(4) 右侧去掉共同酉和相位后，趋于
$$
                (2\pi)^{-1/2}\int e^{ium} m^{-i C_0} T_+ f(m)dm .
$$
另一份相位含 $2T+u$，快降。(4) 也给 $\|\mathcal U v_T\|\to\|v_T\|$，故原波距 $\mathcal L$ 趋零。原波的真长度在上述带内的二次读数与右边极限相同。02 长度前沿 (1) 对同一波取两个门槛之差，给另一份极限，在上式以 $m^{iB}$ 替换 $m^{-i C_0}T_+$。如有限标签稿末节，整锥标准，且两种整锥平凡化只差常标签酉。

两式中的被积变换均连续于 $u$，故在 $u=0$ 比较范数平方，极化并任取两个质量窗，得到
$$
    P_{Y_+}e^{isB}|_{Y_+}=T_+^* e^{-is C_0}T_+|_{Y_+} \qquad(s\in\mathbb R).
$$
右边已经是酉，因此 $Y_+$ 约化模酉并有 (1) 首行。

## 在负端读出 $K$

本节 $z$ 仍为对数长度的 Fourier 参量，$X=e^{\pi z}$。负虚方向的延拓由有限标签稿 (3) 的负端幂展开得到。确切说，沿用周期极点稿的 $N(z)$，则
$$
                  (\alpha X K-I)N(z)^\top
$$
在整个下半平面没有极点。因为每一负端项 $e^{\gamma x}P_\gamma(x)$ 的极点在 $z=-i\gamma$，实局域波稿 (3) 给
$e^{i\pi\gamma}P_\gamma(x+i\pi)=\alpha K P_\gamma(x)$。这里 $d\ell$ 坐标的指数 $\gamma$ 已包括 $\delta$。按该稿先将内紧测试的积分公式用于各个幂次再取逼近单位，矩阵核本身也有同一等式。对每个项在 $x\le0$ 处的 Fourier 积分作向上 $i\pi$ 的移位，得到 $\bar\alpha X^{-1}$ 乘原积分与 $K$ 作用的关系，有限端竖段整。对每阶主部也可直接用
$$
    \int_{-\infty}^0 e^{(\gamma-iz)x} x^j dx
                           =(-1)^j j!(\gamma-iz)^{-j-1}
$$
核算。每一有限深度只用有限项，正端在下半平面无问题。

由周期极点稿 (3) 和 $\Psi(z)\Psi(-z)^\top=Q(X)/D(X)$，
$$
 U(z)^\top=
   c(z)\frac{X-\bar\alpha}{X}
       (X D_- -\alpha D_+) Q(X)^{-\top} \Psi(-z).
$$
此处右端的最后一项要投到 $V_\infty$ 后再用 $Q^{-\top}$，因 $\Psi$ 原本在整个 $V$ 上。可先在全矩阵上求逆，再让两个 $D_\pm$ 消掉 $V_\infty^\perp$。深下半平面 $q$ 无根，$\Psi(-z)$ 可逆，且 $c(z)(X-\bar\alpha)$ 无零无极点，因为 $c$ 在此的极点恰好简单抵消。故有理矩阵
$$
         (\alpha X K-I)(X D_- -\alpha D_+) Q(X)^{-\top}
$$
在 $\mathbb C^\times$ 无极点，每个非零点都能用足够深的代表。它在零点为 $O(X)$，在无穷为 $O(X)$，所以等于 $X N_0$，$N_0$ 为常矩阵。右乘 $Q(X)^\top$，看常数项得 $N_0=\alpha D_+G^{-1}$。二次和一次项分别给 (1) 余下两行。

由 $K Y_-=Y_+$ 及 $Y_+$ 已约化 $e^{isB}$，得 $JY_+=Y_+$。全程没有把来向标签和去向标签预先等同。
