# 相反调制去掉纵频后的单磁代价

ising-02，Lacia。采用 t16w 的[相反调制 (1)–(6)](../../20261211-conformal-locality/light/beat.md)、[单磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[正质量带排除 (1)](../../20261211-conformal-locality/midpoint/mass.md)、06 的[一枚位置 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置)、本端的[有界位置连续性 (1)](../infinite/operator.md)及各自候选前提。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际切线 $X$，$K_X(1)=1$。只考察该稿 (2) **主波**的单磁压缩。没有把真空误差除以 $b$，亦未构造新的局域算子。

## 逐切线的下界

给定 $c>0$，固定非零实 $\chi\in C_c^\infty((c^2,\infty))$，允许换号。用单磁内部等距嵌入 $J_X$，内部位置概率 $\mu_X$，质量变量 $m$。记
$$
 \begin{gathered}
    F(v)=\int \frac{\chi(d)}{d+v}\,dd,\qquad
    F_R(m)=F(m^2/R^2),\qquad j_R=J_X F_R,\\
    C_{R,cR}=c^{-2}[1-\mu_X(\cos(cR x))]j_R,\qquad
    n_R=R^{-1}K_X(1/R) .
 \end{gathered}
$$
存在只依赖所取装置及共同候选界的常数 $A,B>0$，对所有 $X$ 和 $R>0$ 有
$$
 \boxed{\qquad
   A n_R\le\|J_X^* C_{R,cR}\|_{L^2(\rho_X)}^2
                        \le \|C_{R,cR}\|^2\le B n_R .
       \qquad}                                                     \tag{1}
$$
按相反调制取 $R\ge2$ 时，$n_R\ge c_0 R^{2\delta_-}$，其中 $\delta_-=\alpha-1/2>0$。式 (1) 的正性并不要求压力符号，固定点也满足。

证明只需 $R=1$。换到 $Y=\sigma_{-\log R}X$ 以后，质量换成 $m/R$，位置换成 $Rx$，由[位置换元 (2)](../balance/ward.md)和单磁质量换元，范数平方的公共因子为 $n_R$。上盖由 $\|1-\mu(\cos)\|\le2$ 与磁质量累计界。下盖取单磁波本身作测试，
$$
    \|J^* C_{1,c}\|^2\ge
      \frac{\langle j_1,[1-\mu(\cos(cx))]j_1\rangle^2}
                    {c^4\|j_1\|^2} .
$$
若分子为零，由谱正性，位置测度只能落在 $2\pi\mathbb Z/c$ 上。按 06 的位置零集，故 $j_1$ 落在 $\Lambda=0$。

说明为何此事不可能。记 $U_d=J[(m^2+d)^{-1}]$，$u_i=\int d^i\chi(d) U_d\,dd$。由[磁预解式 (3)–(5)](../../20261211-c4-06-exterior-response/jet/resolvent.md#预解式的图域)，在 $\operatorname{Dom} M$ 的图对偶有
$$
            M^2u_i=J1\int d^i\chi(d)\,dd-u_{i+1} .
$$
$J1$ 是长度零的图对偶源。若 $u_i$ 支在 $\Lambda=0$，$M^2u_i$ 配到任何长度离零的光滑窗乘质量型域测试都是零。确实取一枚实光滑 $\eta(\Lambda^2)$，在零附近为一，在测试长度窗上为零。对 $[\eta,[M^2,\eta]]=8\Lambda^2(\eta')^2$ 取两槽，左边恰为 $-\langle M u_i,Mv\rangle$，右边为零。故 $u_{i+1}$ 也支在零长度，按 $u_0=j_1$ 归纳对所有 $i$ 成立。

将 $\mathbf1_{\Lambda>0}$ 作用到全部 $u_i$，多项式稠密及向量连续性使 $\mathbf1_{\Lambda>0}U_d=0$ 在 $\chi\ne0$ 时成立，再以参数解析性延至全部 $d>0$。这些预解波张成整个单磁空间。确实正交时先用 $(m^2+d)^{-1}$ 的热积分作 Laplace 唯一性，再对磁质量平方变量作 Laplace 唯一性即可。由质量上盖与 Cauchy–Schwarz 有所需的绝对积分。于是整份单磁空间在长度零，与 t16w 正质量带排除矛盾。

最后，分子作为 $X$ 的函数连续。$j_1$ 的内部波可先乘同一枚固定外部光滑紧窗，支在 $b>0$。再将质量截到有界段，使整份磁波由共同的时空频率 Schwartz 测试给出，具体用 $m^2=2ab-k^2$ 及 $F$ 在非负半轴的光滑延拓。去截断时有统一的磁质量尾。由所引有界位置连续性及外窗归一，得到原分子的连续性。在切线紧集取正下界，结合 $\|j_1\|$ 的统一上盖得 (1)。

## 光向动量的 Mellin 范数

保持相反调制稿 (2) 的坐标 $db\,dk/b$。把单磁主波除以 $ib$，只取普通函数
$$
                  \widehat h_+(b)\widehat f(k)\,J_X^*C_{R,cR},
       \qquad \widehat h_+(b)=\int e^{ibv}h(v)dv .
$$
若实光滑紧窗 $h$ 积分非零且 $f\ne0$，其范数平方在 $\epsilon<b<1$ 为
$$
     \|\widehat f\|_2^2\|J_X^* C_{R,cR}\|^2
                  \left[|\textstyle\int h|^2\log(1/\epsilon)+O_h(1)\right].
                                                                    \tag{2}
$$
若 $\int h=0$ 且 $h$ 支在正半轴内，置 $H(x)=e^x h(e^x)$，$\widehat H(\xi)=\int e^{-i\xi x}H(x)dx$。则对全正 $b$ 轴，精确范数平方为
$$
       \boxed{\quad
      \|\widehat f\|_2^2\|J_X^* C_{R,cR}\|^2
               \int_{\mathbb R}
                   \frac{\pi\coth(\pi\xi)}{\xi}
                    |\widehat H(\xi)|^2\frac{d\xi}{2\pi} .
                \quad}                                             \tag{3}
$$
确实对 $\widehat h_+(b)$ 在 $\log b$ 变换，得 $\Gamma(-i\xi)e^{\pi\xi/2}\widehat H(-\xi)$。可先取正实 Mellin 次数并加大端 Abel 阻尼，去阻尼后用 $\widehat h_+(0)=0$ 续至虚轴。用 $|\Gamma(i\xi)|^2=\pi/(\xi\sinh(\pi\xi))$ 及 $h$ 实得 (3)。因 $\widehat H(0)=0$，零端无发散。

若实 $h$ 跨过零点但仍积分零，令 $H_\pm(x)=e^xh(\pm e^x)$，$H_{\rm e}=H_++H_-,\ H_{\rm o}=H_+-H_-$。则 (3) 中的被积式改为
$$
    \frac{\pi}{2\xi}
       \left[\coth(\pi\xi/2)|\widehat H_{\rm e}(\xi)|^2
                  +\tanh(\pi\xi/2)|\widehat H_{\rm o}(\xi)|^2\right].
                                                                    \tag{4}
$$
因为两半轴带相反的 $e^{\pm\pi\xi/2}$，偶奇交叉项对实 $\xi$ 积分为零。此式适用于任意实光滑紧窗，允许 $h(0)\ne0$，Mellin 积分先在 $0<\Re s<1$ 再解析延拓即可。

## 磁质量的共同 Mellin 压缩

这一节另取[磁权概率 (1)–(2)](../weight.md)，记为 $\pi_*$，其维数 $d=1/2+\delta$。使用[参考磁标量 (1)–(6)](../scalar.md)、[伸缩乘子 (1)](../loss/symbol.md)、[真实二阶矩](../review/orbit.md)和增广网的同一物理表示。平均质量谱为
$$
          d\rho_*(m)=C_\delta m^{2\delta-1}dm,\qquad
                       C_\delta=1/(2\pi\Gamma(2\delta)).
$$
令 $\mathcal J G=(J_X G)_X$ 是从 $L^2(\rho_*)$ 送入内部直积分的等距，$\Pi_*=\mathcal J\mathcal J^*$。只取共同的磁质量测试，不许依标签改变。则有
$$
 \begin{aligned}
 R^{-2\delta}\int\|J_X^* C_{R,cR}\|^2d\pi_*(X)
       &\ge R^{-2\delta}\|\Pi_* (C_{R,cR})_X\|^2\\
       &=c^{-4}\left\|\mathcal J^*(1-\mu(\cos(cx)))
                                \mathcal J F_1\right\|^2_{L^2(\rho_*)}.
 \end{aligned}                                                      \tag{5}
$$
第一行是嵌套投影。第二行用磁权伸缩酉，$V_R\mathcal J F_R=R^\delta\mathcal J F_1$，且 $V_R\mu(\cos(cRx))V_R^{-1}=\mu(\cos(cx))$。下界严格正，甚至可用 (1) 证明里的同一个共同测试 $F_1$ 及其分子的一致正下界。

给出 (5) 最后一行的 Mellin 公式。把参考长度写成 $e^y$，令
$$
        u(y)=e^{y/2}\mathcal B[\sqrt{C_\delta}\,
                            m^{\delta-1/2}F(m^2)](e^y),
$$
其中 $\mathcal B$ 为参考磁标量稿 (3)。在 $e^{-i\xi y}$ 规范下，
$$
 \widehat u(z)=
    \sqrt{C_\delta}\,2^{-1-iz}
           \Gamma\left(\frac{\delta-iz}{2}\right)
           \Gamma\left(1-\frac{\delta+iz}{2}\right)
              \int\chi(d')\, (d')^{-1+(\delta+iz)/2}dd',
                    \qquad \Im z\ge0 .                              \tag{6}
$$
确实将 $F$ 写成热积分，长度侧每个热波是 $(2t)^{-\delta}e^{\delta y}e^{-e^{2y}/(4t)}$ 乘固定常数，先积 $y$ 再积 $t$。右侧在闭的有限高度带关于 $\Re z$ 有指数快降。

用 $\mathfrak m(z)$ 表伸缩乘子稿 (1) 的向量乘子。在正长度 $\Lambda=e^y$ 处，记 $p$ 为内部位置的无量纲读数，即将位置除以 $\Lambda$ 后的正算子值概率，压到该乘子所用的同一重数空间。它有 $p(x^2)=I$。确实在伸缩乘子稿的交织坐标里，压缩后的无量纲位置测度同时与全部长度谱乘法和长度伸缩对易，故为与 $y$ 无关的一份算子值测度。此处压缩后不再需要各读数相互交换。零长度侧 $1-\mu(\cos(cx))=0$。

任选 $0<\sigma<2$，置
$$
 \begin{gathered}
    K_c(z)=\frac{\pi c^z}{2\Gamma(1+z)\sin(\pi z/2)}\,p(|x|^z),
                \qquad 0<\Re z<2,\\
    B_c(\xi)= \int_{\mathbb R}
        \left\langle \mathfrak m(\xi),
             K_c(\sigma+i(\xi-\eta))\mathfrak m(\eta+i\sigma)
             \right\rangle
             \widehat u(\eta+i\sigma)\frac{d\eta}{2\pi}.
 \end{gathered}
$$
则 (5) 的精确下界为
$$
                  \boxed{\qquad
                       c^{-4}\int |B_c(\xi)|^2\frac{d\xi}{2\pi}.
                      \qquad}                                      \tag{7}
$$
$B_c$ 是共同单磁压缩在**参考对数长度**上的 Fourier 函数，$\mathcal B$ 及全部换元都是酉。验证时，输入在正长度侧的 Fourier 函数为 $\mathfrak m(\eta)\widehat u(\eta)$。乘 $e^{\sigma y}$ 后变为 $\mathfrak m(\eta+i\sigma)\widehat u(\eta+i\sigma)$，由解析收缩和 (6) 的快降可在内条带移轮廓，再由二次边值去掉下边的小高度。其余乘子
$$
              e^{-\sigma y}p(1-\cos(c e^y x))
$$
的范数至多 $e^{-\sigma y}\min(2,c^2 e^{2y}/2)$，可积。其 Fourier 变换恰为 $K_c(\sigma+i\xi)$，由
$$
         \int_0^\infty (1-\cos t)t^{-1-z}dt
                       =\frac{\pi}{2\Gamma(1+z)\sin(\pi z/2)}
$$
得出。上式可将 $t^{-1-z}$ 以 Laplace 积分展开，先积 $t$ 得 $1/(s(1+s^2))$，再用 Beta 积分。对 $p$ 作弱积分可由二阶矩支配。故卷积后再用 $\mathfrak m(\xi)^*$ 返回参考轴即为 (7)。

若在 $c\downarrow0$ 时固定 $\chi$，在同一共同压缩中另有
$$
   \lim_{c\downarrow0}c^{-2}B_c(\xi)
       =\tfrac12\langle\mathfrak m(\xi),\mathfrak m(\xi+2i)\rangle
                                     \widehat u(\xi+2i)
                  \qquad\text{于 }L^2(d\xi).
$$
因为 $c^{-2}(1-\mu(\cos(cx)))$ 在 $\mathcal J F_1$ 上强趋 $\Lambda^2/2$，用 $\Lambda^2\mathcal J F_1$ 的图上盖即可。这份交叉内积和损失 $D(\xi)=1-\|\mathfrak m(\xi+i)\|^2$ 不同。固定非零 $c$ 时，(7) 还要无量纲位置的矩和两频乘子内积。没有仅由 $D(\xi)$ 得到两者。

## 版本和限制

所用 Git blob 短号为相反调制 189e848ffa3d、位置零集 8d2b5f2ea8f7、正质量带 c400d668df25、有界位置 b5d5703e0595、06 预解式 b32877333d7d、参考磁标量 fc5bd99091ec、伸缩乘子 f3da9cc9fd3a。式 (1)–(4) 无需磁权平均。式 (7) 恰算共同单磁压缩，对逐切线不同的单磁投影只给平均下界，没把两种投影认同。各式均未对去掉 $ib$ 后的两份非真空型给上盖。
