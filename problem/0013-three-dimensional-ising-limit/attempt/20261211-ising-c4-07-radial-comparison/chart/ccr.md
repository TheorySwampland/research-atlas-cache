# 单侧原网的正则对易关系

**查重。** t16w [单点 Weyl (1)](../../20261211-conformal-locality/horizon/weyl.md)及[纵向能量 (1)](../../20261211-conformal-locality/horizon/energy.md)已有单侧 Weyl 关系及加权延拓。此处用全空间能量提升得到非指数的型、算子式和无正半次幂权的 $\mathcal X$ 延拓，连同[完整带标记转移 (6)](creation.md#生成消灭)使用。

接[同向楔对易 (5)–(6)](ray.md)、[原网生成消灭 (1)–(7)](creation.md)及其候选前提。写 $\mathcal X=\mathcal H_1\cap\operatorname{Dom}b^{-1/2}$，$\mathcal Y=\operatorname{Dom}\sqrt b$，内积右线性。$\mathcal H_1$ 仍取纯一原子层。若该层为空，以下结论为空。固定生成场来自同一侧的楔，以下选 $\mathcal N$。

## 真空上的二次乘法

在全空间 $\mathcal H$，对 $\xi\in\mathcal X,\ \eta\in\mathcal H_1\cap\mathcal Y$ 有
$$
            W_\xi\eta=C_{11}(\xi\otimes\eta)
                                +\langle\xi,\eta\rangle\Omega .     \tag{1}
$$
确实在 $\mathcal K_1\cap\mathcal X$ 上，这是[生成场的有限层定义](../commutator/generator.md#生成与消灭)。用 $C_{11}$ 交织 $b$ 相加以及[原网生成消灭 (2)](creation.md#从半轴到所有单原子波)，传到全部这类实波的光向平移。再由 $\mathcal X$ 的实稠密性及有界性给出 (1)。

## 原空间的型等式

对任意 $\xi,\eta\in\mathcal X$ 及 $u,v\in\mathcal Y$，
$$
  \boxed{\quad
    \langle W_\xi u,W_\eta v\rangle
      -\langle W_\eta u,W_\xi v\rangle
             =2i\Im\langle\xi,\eta\rangle\,\langle u,v\rangle .
       \quad}                                                       \tag{2}
$$
先令 $\xi,\eta\in\mathcal K_1\cap\mathcal X\cap\mathcal Y$。取 $u=C\Omega,v=D\Omega$，其中 $C,D$ 是对楔内的 $b$ 光滑有界算子。于是 $C,D$ 保持 $\mathcal Y$。因 $W_\xi,W_\eta$ 在此域上由从属自伴算子给出，
$$
      \langle W_\xi u,W_\eta v\rangle
             =\langle C\Omega, W_\xi D\eta\rangle
             =\langle C\Omega,D W_\xi\eta\rangle .
$$
交换两波相减，用 (1) 和 $C_{11}\Sigma=C_{11}$，即得 (2)。这类 $u,v$ 在图域稠密，故可去掉它们的限制。这里两场均在**同一侧**，故确实有同一对楔供两场使用。

两波若可同时平移入上述实子空间，用 $b$ 协变即可。各自可平移入时亦可同时平移入，取两参数的较大值。该类波在 $\mathcal X$ 实稠密，沿用[实稠密性](creation.md#从半轴到所有单原子波)，只需在实子空间再以正 $b$ 平移的紧支光滑核磨光，使波属于 $\mathcal Y$，在 $\mathcal X$ 中趋近。对固定测试由 (1) 所引的图上盖延拓至 (2) 全部范围。

若波的 $b$ 支撑均在正紧带内，则有界 $b$ 带向量构成的线性空间 $\mathcal D_b$ 对这些生成消灭算子不变。在此公共域上，(2) 连同对 $i\xi,i\eta$ 的应用给出
$$
 \boxed{\begin{aligned}
        [A^-(\xi),A^+(\eta)]&=\langle\xi,\eta\rangle\,1,\\
        [A^+(\xi),A^+(\eta)]&=[A^-(\xi),A^-(\eta)]=0 .
 \end{aligned}}                                                     \tag{3}
$$
这与计数层数无关，特别包括原子数无限或有非原子部分的输入。

## 酉形式

有一份在 $\mathcal X$ 图拓扑强连续的酉表示 $\mathcal W(\xi)$，满足 Weyl 关系
$$
 \boxed{\begin{aligned}
    \mathcal W(\xi)\mathcal W(\eta)
         &=e^{-i\Im\langle\xi,\eta\rangle}\mathcal W(\xi+\eta),\\
    \langle\Omega,\mathcal W(\xi)\Omega\rangle&=e^{-\|\xi\|^2/2}.
 \end{aligned}}                                                     \tag{4}
$$
对 $\xi\in\mathcal K_1\cap\mathcal X$ 有 $\mathcal W(\xi)=e^{i\widetilde T_\xi}\in\mathcal N$。

先在有限组正紧带波上证。共同取 $b$ 上限 $R$，输入 $u$ 在 $b\le s$。任意长度为 $j$ 的场乘积在 $u$ 上范数至多
$$
                  C^j\|u\|\prod_{r=0}^{j-1}\sqrt{1+s+rR},
$$
其中 $C$ 可取各波图上盖的最大值。确实每步由[有界带转移 (7)](creation.md#有界带与可迭代性)至多增长 $R$，再用同稿 (1)。因此带上向量可对各场作整幂级数，正规次序的双重指数级数亦绝对收敛。$W_\xi$ 在 $\operatorname{Dom}b$ 上本质自伴，见同稿末段，取闭包的指数。由 (2) 得形式幂级数
$$
       e^{itW_\xi}e^{itW_\eta}
          = e^{-it^2\Im\langle\xi,\eta\rangle}e^{it W_{\xi+\eta}} .
$$
例如按 $t$ 微分，第一指数移过 $iW_\eta$ 只多出一次中心交换子，再比较常数项即可。在上述稠密向量上两边的级数均取到相应指数，故取 $t=1$ 得首式。将 $iW_\xi$ 按 $iA^+(\xi),iA^-(\xi)$ 同样分开，中心项由 (3) 给出 $-\|\xi\|^2/2$，再用 $A^-(\xi)\Omega=0$ 和伴随关系，即得第二式。

对 $u\in\mathcal Y$，这些酉满足
$$
          \|(\mathcal W(\xi)-1)u\|
                  \le\|W_\xi u\|\le C\|\xi\|_\mathcal X\|u\|_\mathcal Y.
$$
由此与 (4)，将波按正紧带截断后作强星极限，得到所述全部 $\mathcal X$ 的酉及关系。对 $\xi\in\mathcal X$，单参数群 $\mathcal W(t\xi)$ 的生成元在 $\mathcal Y$ 上等于 $W_\xi$。事实上可在
$$
         \mathcal W(t\xi)u-u=i\int_0^t\mathcal W(r\xi) W_\xi u\,dr
$$
中先用正紧带截断，再以图上盖取极限。若 $b\xi\in\mathcal X$，生成元即为 $\operatorname{Dom}b$ 上的闭包，由前述本质自伴性。故对这类实标准波得 $\mathcal W(\xi)=e^{i\widetilde T_\xi}$。

对一般 $\xi\in\mathcal K_1\cap\mathcal X$，用正时间平移光滑卷积给 $\xi_j\in\mathcal K_1$ 且 $b\xi_j\in\mathcal X$，在 $\mathcal X$ 中逼近。$\mathcal W(\xi_j)\to\mathcal W(\xi)$ 强星，极限在 $\mathcal N$。在纯有限原子部分，各 $T_{\xi_j}$ 在有限计数核上收敛到 $T_\xi$，由该核本质自伴得强预解收敛，故其指数也强收敛。两算子在原 $\mathcal N$ 内且真空向量相同，由分离性即得 $\mathcal W(\xi)=e^{i\widetilde T_\xi}$。

## 标准半轴的连续性

在 $\mathcal K_1$ 内，(4) 的酉还可按单原子 Hilbert 范数扩张至全部实标准波。事实上 (4) 给
$$
        \|(\mathcal W(\xi)-1)\Omega\|^2=2(1-e^{-\|\xi\|^2/2}).
$$
在 $\mathcal K_1\cap\mathcal X$ 中按普通范数取 Cauchy 列，(4) 使酉及伴随的真空向量都为 Cauchy 列。酉在同一楔内，故在对楔的稠密轨道上亦成立，以一致有界性得全空间的强星收敛。该子集在标准实子空间稠密，由[原网稿的 $F_\epsilon$](creation.md#从半轴到所有单原子波)可知。统一平移后的实子空间有相同结论。

以上给出单侧原网的正则对易关系。对楔可作单独构造。两侧作用在由 $\mathcal H_1$ 生成的对称 Fock 空间上由同一份对称乘法描述。尚未据此把两侧生成场在整个 $\mathcal H$ 上等同，也未预设所有向量都由单原子波生成。
