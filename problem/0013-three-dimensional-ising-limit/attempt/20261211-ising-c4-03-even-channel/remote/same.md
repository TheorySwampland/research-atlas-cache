# 两份宏观半空间在余量共同核上给同一真空副本

ising-max-03，Lacia。模型、坐标、候选输入及记号如[半空间作用 (1)–(4)](image.md)和[弯曲远楔 (1)](bend.md)。$R_i\to_\omega\infty$，宏观 $(u',v',y')=(u,v/R_i^2,y/R_i)$，$Y$ 是该单位下的目标真空网，$A,D$ 是微观两份余量，$\mathcal E=\mathcal T\cap\ker A\cap\ker D$。所有式子均对所取的一列和同一 $Y$ 使用。以 $a_Y,Q_Y$ 表宏观原网的相应生成元。

## 共同嵌入

有等距
$$
     \boxed{\quad
       J:\mathcal H_Y\otimes\mathcal E\longrightarrow\mathcal T,
          \qquad J(\Omega_Y\otimes z)=z,\qquad
          \tau_\pm(C)J=J(C\otimes1)
                      \quad(C\in\mathfrak A_\pm^Y).
       \quad}                                                       \tag{1}
$$
其像约化两份作用，且
$$
        \boxed{\quad
              A J=J(a_Y\otimes1),\qquad D J=J(Q_Y\otimes1).
              \quad}                                                \tag{2}
$$
无界等式按谱演算。对[横环 (4)](image.md)，同样有 $FJ=J(H^Y_{n,g}\otimes1)$。$\mathfrak B$ 在该像上的作用经 $J$ 只在 $\mathcal E$ 上作用，因其与 $\tau_\pm$ 对易且约化 $\mathcal E$。

先在 $\ker A$ 上。对任意有限多个严格含于 $v'>0$ 的宏观菱形，取 $c$ 大于它们的全部 $u'$ 上界，取 $V_i=\epsilon R_i^2$ 小于这些区域中全部原 $v$ 坐标。由[单向远楔 (1)](half.md)得到其任意乘积在 $z\in\ker A$ 上的态正是真空乘范数平方。负侧同理。极化给出两份等距
$$
               J_\pm(C\Omega_Y\otimes z)=\tau_\pm(C)z .
$$
任意一枚内菱形的真空循环性给出定义域稠密。由[半空间作用 (2)](image.md)，它们分别交织 $a_Y$ 与 $A$。以下先将第二因子限制到 $\mathcal E$。用同稿中 $D$ 的两侧半群共轭和 $Dz=0$，在 $W_{\pm,0}^Y$ 的真空腿上得到 $D$ 的交织，对右侧先取正半群，左侧先取负半群。真空循环给出每侧全空间上的等式，酉性及宏观酉的满射性给全部实参数。对离零横窗用 $Fz=0$ 和 (4) 得相同结论。

## 一枚公共小菱形

取 $g\ge0$ 光滑紧支，离零且不恒为零，令 $V=e^{iH^Y_{n,g}}$。宏观右半空间 $v'>0$ 与代数 $\operatorname{Ad}V\mathcal M_Y(W_{-,0}^Y)$ 对应的变形左楔有公共小菱形 $O$。确实后者的内部判据为
$$
       u'>0,\qquad v'<\inf_s\left(g(s)+\frac{(y'-s)^2}{2u'}\right).
$$
在 $g(y')>0$ 处固定 $u'>0$，右边严格正，可选正 $v'$ 并留严格余量。区域判据见 08 [截锥对偶 (2)][profile]。

任取 $C\in\mathcal M_Y(O)$，稍扩大仍留在交集，按共同提升取 $C_i$。由区域判据，在原网上有
$$
           e^{-iF_i} C_i e^{iF_i}\in\mathcal M_i(W_-).
$$
在宏观单位，左边的两份真空腿分别强趋于 $V^*C V$ 及其伴随的真空腿。由[整楔换腿](image.md#为什么宏观列保持原来的空间)，
$$
                   e^{-iF}\tau_+(C)e^{iF}
                                          =\tau_-(V^*CV) .
$$
因此对 $z\in\mathcal E$，
$$
       J_+(C\Omega_Y\otimes z)
           = e^{iF}J_-(V^* C\Omega_Y\otimes z)
           = J_-(C\Omega_Y\otimes z).
$$
用这**一枚**小菱形的真空循环即证两等距相同，得到 (1)–(2)。这一步不从两边分别相等的边际推出联合态相等。

## 一份振子间隙

在 $J$ 像中去掉 $\mathcal E$，由正 $b_Y$ 上的外横轴和宏观真空补无零射线，得到
$$
         \boxed{\quad
           A+D/2\ge1/2
             \quad\text{在 } J((\mathcal H_Y\ominus\mathbb C\Omega_Y)
                                        \otimes\mathcal E).
              \quad}                                               \tag{3}
$$
右边按型和。只要 $z\in\mathcal T\cap\ker A$ 且 (4) 所用一枚非零 $F$ 满足 $Fz=0$，上述左右等距在 $\mathcal H_Y\otimes z$ 上相等的结论仍然成立；该条件不够用 $D$ 的交织及 (3)。

**边界。** 本文是任意一枚变化尺度上的定理。没有证明所有这类 $J$ 像之并稠密，也没有证明 (3) 对每个 $\mathcal E^\perp$ 向量成立。$z$ 在原单位中的全局磁律仍可能与微观真空不相交。

[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
