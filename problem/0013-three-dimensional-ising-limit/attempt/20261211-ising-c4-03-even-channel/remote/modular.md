# 两个相反的弯曲楔限制混合态的低秩部分

ising-max-03，Lacia。取[两份正代表](../cone/pair.md)的题定逐切线楔标准形和热延拓输入，采用 t16x [真空换腿 (6)][rank]。不对角速率或真实能量作假设。两楔 $W_\pm$ 的代数 $\mathcal M_\pm$ 互为交换子，纵推进 $U_s=e^{isB}$，右楔模算子 $\Delta=e^{-2\pi B}$。

## 断言

取自伴 $X$，允许两号，$U_s X U_s^*=e^s X$。设 $V=e^{iX}$，$V\Omega=\Omega$。概率密度算子 $\sigma\ge0$（迹一）满足
$$
 \|\sigma-\omega_\Omega\|_{(V\mathcal M_- V^*)_*}
       +\|\sigma-\omega_\Omega\|_{(V^*\mathcal M_+ V)_*}\le\epsilon .
$$
任取 $0\le\rho\le\sigma,\ \operatorname{rank}\rho\le N$，$N\ge1$。存在绝对常数 $C,c>0$ 使任意 $T\ge1$ 均有
$$
       \boxed{\qquad
        \operatorname{Tr}\rho\,\mathbf1_{X\ge T}
               \le C\sqrt\epsilon+C\sqrt N\,e^{-cT} .
          \qquad}                                                   \tag{1}
$$
首项不含 $N$。这里 $\rho$ 可以是取若干大特征值所得保留部分，也可以与 $\sigma$ 不对易。$X$ 的负号部分没有同一尾界。

## 两个向量列

在一份辅助可分空间中，取 $\sigma$ 的纯化 $\Psi$，前 $N$ 个分量纯化 $\rho$，余下分量纯化 $\sigma-\rho$。用 $V^*$ 或 $V$ 作用在物理因子，分别得到在左、右楔上的泛函距真空至多 $\epsilon$。由自然锥正代表比较，有两枚从原 Hilbert 空间到放大空间的收缩列 $C_+,C_-$，其分量分别在 $\mathcal M_+,\mathcal M_-$ 中，使
$$
       \| (V^*\otimes1)\Psi-C_+\Omega\|+
       \| (V\otimes1)\Psi-C_-\Omega\|\le 2\sqrt\epsilon .
$$
确实以左楔为例，用左限制态的标准正代表 $\zeta$。$L\zeta\mapsto (L\otimes1)(V^*\otimes1)\Psi$ 在闭张成上等距，补零为左代数交织，故各分量属右楔。再用 $\|\zeta-\Omega\|\le\sqrt\epsilon$。这是在截前 $N$ 个分量**以前**的一次换腿。

以下只取前 $N$ 个分量，记 $x=(C_{+,j}\Omega)_{j\le N}$，$y=(C_{-,j}\Omega)_{j\le N}$。二者普通范数至多一。模半圈与对数凸性给
$$
           \|e^{-\pi B/2}x\|,\ \|e^{\pi B/2} y\|\le N^{1/4}.
$$
例如 $\|e^{-\pi B}x\|^2=\sum_{j\le N}\|C_{+,j}^*\Omega\|^2\le N$。正实轴取任意 $0\le h\le1$，在非正轴补零，有
$$
      \left|\operatorname{Tr}\rho h(X)
                  -\langle y,e^{2iX}h(X)x\rangle\right|
                                      \le2\sqrt\epsilon .           \tag{2}
$$

## 不放大真空误差的解析截止

取 $\delta=10^{-3}$ 和 $T\ge1$，在 $0\le\arg z\le\pi/2,\ z\ne0$ 取
$$
       h_T(z)=\sqrt{\delta T/\pi}
             \int_{-\infty}^{\log(z/T)}
                       e^{-\delta T w^2}\,dw .
$$
按整函数原函数读，实轴非负、至多一，$x\ge T$ 时至少 $1/2$。有
$$
          \sup_{x>0}\left|e^{-2x}h_T(ix)\right|\le C e^{-c T}.       \tag{3}
$$
沿高度 $\pi/2$ 的水平线积分，代价只乘 $e^{\delta T\pi^2/4}$。若 $x\ge e^{-3}T$，由 $e^{-2x}$ 吸收。否则高斯左尾的实部上端小于 $-3$，也有严格负幂指数。与用高次单项式切尾不同，此处在 (2) 的实边仍有共同上盖一。

将以下实轴的恒等式延至 $s=i\pi/2$，
$$
  \langle y,e^{2iX}h_T(X)x\rangle
     =\left\langle U_{\bar s}y,\,
           \mathbf1_{X>0}e^{2i e^s X}h_T(e^s X)U_s x\right\rangle .
$$
右式在整个闭条带有界（允许固定 $T$ 的上盖），内部解析，实边由协变性为常数，故解析延拓仍为同一值。非正轴用零延拓，所有有界演算限于正谱，尤其未对负谱使用 $e^{-2X}$。按 (3) 和两个四分之一圈范数，所得绝对值至多 $C\sqrt N e^{-cT}$。代入 (2)，证毕。

[rank]: ../../20261211-ising-kac-fold/modular/rank.md
