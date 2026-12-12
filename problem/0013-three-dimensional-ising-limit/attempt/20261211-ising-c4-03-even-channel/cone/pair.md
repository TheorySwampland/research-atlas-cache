# 楔上左右两份正代表的能量

ising-max-03，Lacia。2026-12-12 UTC。题定三维最近邻单位耦合、精确临界零场无限体积自由态任一实际磁切线的增广网。采用 t16x [楔对偶和模半圈 (1)–(2)][dual]、08 [代数半侧包含 (2)][cut]、02 [截锥 (1)][cap]、[法向热核的半圈][heat]及各自候选输入。以下不用尺度不变性或纯幂二点。

坐标 $2du\,dv-dy^2$，右楔 $W=\{u<0<v\}$，$a,b$ 是 $u,v$ 的正平移生成元，$2ab=k^2+M^2$。右楔代数 $\mathcal M$，真空 $\Omega$，模共轭 $J$，模算子 $\Delta$，自然锥 $\mathfrak P$。真实二次光荷 $Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。采用此坐标时的振子型为
$$
                   h[v]=\|\sqrt a\,v\|^2+\tfrac12\|\sqrt Q\,v\|^2 .
$$
只作型和。

## 两份正代表

任取向量 $v$，令 $w_+(v),w_-(v)\in\mathfrak P$ 分别为 $v$ 在 $\mathcal M,\mathcal M'$ 上的向量泛函的标准正代表。两锥相同，两份代表的范数均为 $\|v\|$。对 $D=a,b,Q$ 分别有
$$
  \boxed{\quad
       \|\sqrt D\,w_+(v)\|^2+\|\sqrt D\,w_-(v)\|^2
                    \le 2\|\sqrt D\,v\|^2 .
     \quad}                                                        \tag{1}
$$
特别 $h[w_+]+h[w_-]\le 2h[v]$。真空重叠有
$$
  \boxed{\qquad
        0\le\langle\Omega,w_\mp(v)\rangle
              \le\sup_{C\in\mathcal M_\pm,\ \|C\|\le1}
                                      |\langle C\Omega,v\rangle|,
           \qquad
        \mathcal M_+=\mathcal M,\quad\mathcal M_-=\mathcal M' .
       \qquad}                                                     \tag{2}
$$
注意 (2) 的两号相反。

**热算子。** $e^{-tD}$ 对两行放大后的自然锥也保持正性。确实 $\Delta^{is}=e^{-2\pi is B}$，$e^{is B}$ 是纵推进，$b,Q$ 的共轭倍率为 $e^s$，$a$ 为 $e^{-s}$。$U=e^{it b},e^{it Q},e^{-it a}$ 在 $t\ge0$ 都固定真空且将 $\mathcal M$ 共轭进自身。对自然锥生成元有
$$
          e^{-tD}\Delta^{1/4} A\Omega
                =\Delta^{1/4} U A U^*\Omega\qquad(A\in\mathcal M_+^+).
$$
这里 $\mathcal M_+^+$ 表右楔正元。确实在推进实边共轭 $U$，取参数 $s=i\pi/2$，三份算子分别给 $e^{-tb},e^{-tQ},e^{-ta}$。带内由正能量给有界解析演算。在 $A\Omega$ 上亦可直接将 $e^{isB}U A\Omega$ 和共轭后的乘积从实边延拓，因 $UA\Omega=UAU^*\Omega$ 属于半圈域。张上有限矩阵的标准迹空间后用相同的 $U\otimes1$ 即得放大版本。$JD J=D$ 也由几何或模半侧关系成立。

**矩阵锥。** 标准形中有偏等距 $u\in\mathcal M$ 使 $v=u w_-$，$u^*u$ 是 $w_-$ 在 $\mathcal M$ 的支撑。可在 $\mathcal M'w_-$ 上取 $C'w_-\mapsto C'v$ 的等距，补零即得。于是 $w_+=uJuJ w_-$，用自然锥不变性和两份限制态可直接核对。故
$\langle\Omega,w_-\rangle=\langle u\Omega,v\rangle$，对称地得 (2)。

在放大的标准 Hilbert 空间中
$$
    \begin{pmatrix}w_+&v\\Jv&w_-\end{pmatrix},\qquad
    \begin{pmatrix}w_+&-v\\-Jv&w_-\end{pmatrix}
$$
均在自然锥。对仅有右下角 $w_-$ 的锥向量用 $A J_{\rm mat} A J_{\rm mat}$，取 $A$ 第二列为 $(\pm u,1)^t$ 即可。令热算子逐元作用于第一矩阵，与第二矩阵内积。自对偶性给
$$
       2\langle v,e^{-tD}v\rangle
       \le\langle w_+,e^{-tD}w_+\rangle+\langle w_-,e^{-tD}w_-\rangle.
$$
在 $t=0$ 等号，取右导数或用正谱差商单调收敛得 (1)。

此处无需原向量对 $J$ 实，也不需要左右正代表各自的能量不超过原向量的能量。后续只对和使用 (1)。

[dual]: ../../20261211-ising-kac-fold/modular/wedge.md
[cut]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[heat]: ../../20261211-ising-c4-02-entropy/heat.md
