# 虽有旁观动量，真空放大中的横向零频响应仍消失

沿用[窄角读数](ray.md)及[频率隔离](leak.md)的**条件**。本页在后者的能量有界序列空间 $\mathcal L$ 上工作，$\delta_j\downarrow0$，$Y_j=Y_{\delta_j}$。记 $V$ 为满足[压缩条件 (2)、(5)](leak.md) 的平移交织等距嵌入，从 $\mathcal L_0$ 到 $\mathcal L$。角弧用有限的 $dn$ 测度。为明确应用范围，小空间取固定一枚实际切线的真空表示张量正能旁观表示，再按角积分。旁观表示可以非平凡。为什么实际的全部极限向量应落入这类空间，本文并未解决。

## 响应向量

对固定窄角源，写
$$
       F(f)=V^*\big[\,L_{\delta_j,n}(f)\,\big]\in\mathcal L_0
$$
方括号表示[能量有界序列](leak.md)的类。由[窄角 (1)](ray.md)，这是从实或复 Schwartz 窗到小空间的有界映射，$\|F(f)\|\le C\|f\|_2$，值在共同总 $b$ 正紧带。另有
$$
      \|\sqrt{A_n} F(f)\|\le C\|f'\|_2,\qquad
      F(f(\cdot-l))=e^{-ilD_n}F(f),                               \tag{1}
$$
此处 $D_n=k_n-c_n b_n$，$A_n=(D_n^2+M^2)/(2b_n)$ 为小空间总量。第一式用下半连续及 $V$ 的交织，复窗分实虚部。第二式来自横移协变，约定 $Y=i\partial_{k_n}$，$e^{-ilk_n}$ 共轭使 $Y$ 换成 $Y-l$。原来的 $D_n$ 在 $\psi_{\delta_j}$ 上只有 $O(\delta_j)$，故原输入的相位差对固定 $l$ 给 $o(1)$；也可按[窄角 (1)](ray.md) 对有相同谱支撑的向量直接使用平移后的误差界。

对 $\zeta\in\mathcal L_0$ 取小空间总 $b$ 带足够大以盖住上述带。逐个原纤维用交换概率谱的 Cauchy–Schwarz，结合[窄角 (1)](ray.md)首式和压缩等式，有
$$
       |\langle\zeta,F(f)\rangle|^2
            \le C\|f\|_1\langle\zeta,H_{|f|}\zeta\rangle .         \tag{2}
$$
最后一份荷只在物理因子上。$|f|$ 允许先作 Schwartz 一致逼近，使用 $b$ 带算子范数。特别 (2) 对物理因子为真空的任何旁观态给零，故下文只看该物理因子的非真空部分。

## 横向冲量的连续版本

在小空间中将物理因子按
$$
   \frac{db_0\,dk_0}{2b_0}\otimes d\sigma(\omega)
$$
分解，$b_0,k_0$ 是其光向和横向动量，$Y=i\partial_{k_0}$，$\omega$ 是内部位置概率 $\rho_\omega$ 的共同谱变量，保留任意重数。旁观因子另按其平移谱分解，记其 $b_1,k_1$，连同角变量 $n$ 都放入基测度 $d\beta$。以下把 $db_0/(2b_0)$ 与 $d\sigma$ 也计入 $d\beta$，仅留一个外坐标。于是
$$
        D_n=k_0-\tau,\qquad
        \tau=c_n(b_0+b_1)-k_1,\qquad r=k_0-\tau .
$$
变量 $r$ 不是径向长度。作 $Y$ 表示，$\zeta(Y)=(2\pi)^{-1/2}\int e^{ik_0Y}\zeta(k_0)\,dk_0$。此时 $H_g$ 是 $b_0\int g(Y+x)\rho_\omega(dx)$。所有向量只需取 $b_0+b_1$ 在固定正紧带，上界记为 $B$。

令 $\lambda_\epsilon$ 是实非负紧支光滑近似单位，支持缩到零。对 $Y$ 连续且上确界关于 $d\beta$ 二次可积的测试向量，(2) 右边在 $f=\lambda_\epsilon$ 时趋于
$$
                  C\int d\beta\, b_0\int
                            \|\zeta(-x)\|^2\,\rho_\omega(dx).
$$
沿一枚固定子列或同一超滤子取左边开方前的配对极限。所得共轭线性泛函只依赖 $\sqrt{b_0}\zeta(-x)$，故由 Hilbert 空间延拓及 Riesz 表示，存在 $h\in L^2(d\beta\,\rho_\omega(dx))$ 使
$$
 \lim_\epsilon \langle\zeta,F(\lambda_\epsilon)\rangle
       =\int d\beta\,\sqrt{b_0}\int
                    \langle\zeta(-x),h(\omega,x)\rangle\,\rho_\omega(dx).
                                                                    \tag{3}
$$
记号省略 $h$ 对其余基变量的依赖。这里不用估计 $F(\lambda_\epsilon)$ 的全范数，它可随 $\epsilon$ 发散。

由 (1) 对 $\lambda_\epsilon$ 平移再以 $f(l)$ 积分，左端在极限中为 $\langle\zeta,F(f)\rangle$，因为 $f*\lambda_\epsilon\to f$ 于二次范数。为说明 (3) 与平移积分的交换，只取在 $r$ 上紧支且一阶可积范数关于 $d\beta$ 二次可积的测试。对 $e^{ilD_n}\zeta$，$Y$ 的上确界及其随 $l$ 的 Lipschitz 常数均有共同的二次上盖，因 $r$ 在紧带。由 (2) 可用有限 Riemann 和一致逼近平移积分，尾用 $f$ 的快降。这也适用于超滤极限。于是取 $\widehat f(r)=\int e^{-irl}f(l)\,dl$，
$$
 \boxed{\quad F(f)(r)=\widehat f(r)v(r),\qquad
 v(r)=\frac{\sqrt{b_0}}{\sqrt{2\pi}}\int
             e^{i(r+\tau)x}h(\omega,x)\,\rho_\omega(dx).\quad}        \tag{4}
$$
由 $\rho_\omega$ 为概率，$b_0\le B$，$v$ 在 $L^2(d\beta)$ 中有界且强连续。这个连续性比只从横移交织得到的本性有界更强。

## 零频

取 $f_R(y)=f(y/R)$，$f$ 实紧支光滑且在零邻域等于一。由 (1)
$$
       \|\sqrt{A_n} F(f_R)/\sqrt R\|\le C_f/R .
$$
在物理因子的 $M_0\ge\eta>0$ 带内，总质量 $M\ge M_0$ 由两个前向动量相加得到，故 $A_n\ge\eta^2/(2B)$。此物理质量投影与 $r$ 无关，因为 $M_0$ 只在物理重数上作用，虽不必和 $\rho_\omega$ 对易。因此由 (4)，
$$
       \int |\widehat f(s)|^2
           \|\mathbf1_{\{M_0\ge\eta\}}v(s/R)\|_{L^2(d\beta)}^2 ds
                         \longrightarrow0 .
$$
用强连续性及[实际切线的完整零质量排除](energy.md)，在非真空物理部分令 $\eta\downarrow0$，得
$$
                 v(0)=0,\qquad \|F(f_R)\|=o(\sqrt R).              \tag{5}
$$
对任意 $\zeta$ 若 $r\mapsto\|\zeta(r)\|_{L^2(d\beta)}$ 有界，则更有 $\langle\zeta,F(f_R)\rangle\to0$，由 (4) 换元 $s=Rr$ 并用 $\widehat f$ 一次可积。特别 $\zeta=H_g w$ 满足该条件，$g$ 为 Schwartz 窗，$w$ 为总 $b$ 紧带上的任意向量。因为在 $r$ 上这只是以 $(2\pi)^{-1}b_0\widehat g(q)\int e^{iqx}\rho_\omega(dx)$ 作卷积，核算子范数有二次可积上盖。

## 高频输出检验

由[频率隔离 (3)](leak.md)，若 $\widehat g$ 支在 $|q|\ge m>0$，$w$ 是总 $M<m$ 的小空间向量，则
$$
 \begin{split}
   \lim_{R\to\infty}
   \left\langle Vw,
       \big[\,\delta_j^{-1/2} H_{n,g}H_{n,f_R} W_{\delta_j}\psi\,\big]
                                                      \right\rangle
     &=\lim_{R\to\infty}\langle H_{\bar g} w,F(f_R)\rangle=0 .
 \end{split}                                                       \tag{6}
$$
方括号是固定 $R$ 的能量有界序列类，因 $H_{n,g}$ 在总 $b$ 带有界且由饱和式保持法向半阶域。$w$ 可先截到同一总 $b$ 带，亦可先乘有界角权，特别可乘 $1/\lambda$。在 (6) 中逐次换用[窄角 (3)](ray.md) 的近似源 $\psi'$，先取序列极限和 $R\to\infty$，再去迹误差，得
$$
     \boxed{\quad
         \mathbf1_{\{M<m\}}\, V^*
                    [\,\delta_j^{-1/2} H_{n,g} W_{\delta_j}\psi\,]
                                    =0 .\quad}                     \tag{7}
$$
初始可取旋转光滑的源，其余同一入射紧带按[窄角 (1)](ray.md) 用稠密性补足。这里消去的是**真空放大表示的投影**；若没有该投影穷尽极限表示的输入，不能将 (7) 改成全部输出的范数结论。
