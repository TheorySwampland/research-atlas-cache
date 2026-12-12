# 临界实时间能量密度

取[输入](input.md)的同一条欧氏不变、反射正磁切线，使用 t16v [有号磁首项](../20261211-tangent-uniqueness/higher/signed.md)、[任意外图样的磁点连续性 (6)](../20261211-tangent-uniqueness/fk/trace.md)和[锐面](../20261211-tangent-uniqueness/fk/sharp.md)，以及 t13v [实时间磁场 (1)–(5)](../20261211-ising-kac-fold/modular/energy.md)。所用的有限能带论证参照 08 的[实时间应力 (3)–(4)](../20261211-ising-c4-08-even-spectrum/operator.md)，此处构造的是另一枚翻号偶标量。证明不需要应力输入、已改温的估计或 $K_X$ 原点可积。记 $\mathcal H=L^2(\pi)$，$E_s=e^{-sH}$，$N=1+H$，$\mathcal D_\infty=\cap_{m\ge0}\operatorname{Dom}N^m$。

**结论**。在原磁 Hilbert 空间上有局域、Hermitian、翻号偶的标量 Wightman 场 $\epsilon$。与磁场 $\sigma$ 的全部联合真空函数在严格欧氏时间序处是[分离热插入](input.md)的核。写 $W_\rho$ 为[由有界锐磁平方构造的读数 (1)](cutoff.md)，$\epsilon_\rho(f)$ 表该乘法用原临界实时间演化、再以 $f$ 在时空积分。对任意 $m\ge0$ 及某个 $\zeta>0$（可缩小），有
$$
 \boxed{\begin{aligned}
 \|N^m\epsilon(f)\xi\|&\le C_m p_m(f)\|N^{m+d}\xi\|,\\
 \|N^m(\epsilon_\rho(f)-\epsilon(f))\xi\|
                &\le C_m \rho^\zeta p_m(f)\|N^{m+d+\zeta}\xi\| .
 \end{aligned}}
 \tag{1}
$$
$p_m$ 为有限 Schwartz 半范数，$d<2$ 仍为热上指数，可取 $d+\zeta<2$。实 $f$ 紧支于开区 $O$ 内时，该场在 $\mathcal D_\infty$ 上的闭包从属于原磁场代数 $\mathcal W(O)$。没有把存在这一实时间场与存在欧氏概率空间内的时间零能量乘法等同。

## 正能量间隙的点型

令
$$
            P(s)=K_X(s e_1)^{1/2},\qquad
            M(s)=\langle\sigma(0)\sigma(s e_1)\rangle^{1/2}_{\rm E}.
$$
后一核在分离处由磁点连续性、反射比较及磁矩收敛得到，$M(s)$ 与 $u_R g_{sR}$ 的上下极限可比，$P(s)$ 同理用 $\lambda_R p_{sR}$，均允许全部 $s>0$。尺度比保留[滑动幂 (2)](input.md)。以下用 $s$ 作时间间隙时写 $\|D\|_s=\|E_s D E_s\|$，先理解为有界型的范数。

给 $h,k>0$，在 $\xi,\eta\in L^2(\pi)$ 之间，
$$
   \langle E_h\xi,W_\rho(0,x) E_k\eta\rangle
          =E[\overline{\xi(X_{-h})}\,W_\rho(0,x)\,\eta(X_k)] .
$$
这是面 Markov 性。两端乘积绝对一阶矩至多 $\|\xi\|\|\eta\|$。若 $s=\min(h,k)$，在半径 $c s$ 壳先投影中间读数。由[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)及[有界窗的热荷 (2)–(3)](cutoff.md)可把两个半径 $\rho,\rho'\ll s$ 的投影比较，差至多
$$
       C P(s)[(\rho/s)^\zeta+(\rho'/s)^\zeta].
$$
原格上都与同一枚 $Y_{R,e}$ 比较，热荷趋于一。先对有界连续磁迹柱在两端取极限，再以 $L^2$ 稠密性延伸。于是有同一相容 Hermitian 点型 $\epsilon(0,x)$，并有
$$
        \|\epsilon(0,x)\|_s\le C P(s),\qquad
        \|W_\rho(0,x)-\epsilon(0,x)\|_s
                      \le C P(s)(\rho/s)^\zeta,\qquad \rho\le c s .
 \tag{2}
$$
不同间隙的相容性直接来自各个乘法算子。将间隙吸收入有限能带后定义点型，见下段。对磁点同理，平面正概率窗直径 $\rho$ 的磁平均收敛至 $\sigma(0,x)$，(2) 中 $P$ 换为 $M$，用[任意边界磁差 (6)](../20261211-tangent-uniqueness/fk/trace.md)。同样的上盖对多个互不接触的缓冲盒可同时应用，给出分离联合核和逐点替换估计。实际热标签也可用体磁平方 $V_h$，投影后与同一近邻键比较。欧氏时间不等的混合处由此得到旋转协变的标量核，不因选择了水平磁片而改变。

## 沿能带取实时间

设 $P_j=\mathbf1_{[j,j+1)}(H)$。在 $s=(1+i+j)^{-1}$ 乘回两端带内指数。由 (2) 和 $P(s)\le C s^{-d}$，
$$
    \begin{aligned}
       \|P_i\epsilon(0,x)P_j\|&\le C(1+i+j)^d,\\
       \|P_i(W_\rho(0,x)-\epsilon(0,x))P_j\|
           &\le C\rho^\zeta(1+i+j)^{d+\zeta}.
    \end{aligned}
$$
若 $\rho>cs$，第二行直接用 $\|W_\rho\|_\infty\le C\rho^{-d}$ 和首行。各带的极限相容，给出 $\mathcal D_\infty$ 上的连续型。空间平移用原群，带内空间动量由正能谱至多为相应能量上限，故带内各阶导数也按能量多项式控制。定义实时间点型为时间平移共轭 $e^{itH}\epsilon(0,x)e^{-itH}$。每一块以 $f$ 积分时提出 $e^{it(i-j)}$，带内其余频率不超过一，任意阶分部积分得任意次 $(1+|i-j|)^{-1}$ 的增益。将 $(1+i)^m$ 与能量多项式均换到 $1+j$，损失再由分部积分支付。带编号的可和卷积即得 (1)。因此涂抹算子保持 $\mathcal D_\infty$，实测试取对称算子。另一方向，(2) 唯一指定这些能带式子，无须作时序重合处的分布延拓。

## 局部从属

设 $f$ 支在 $O$ 的紧子集。对 $B\in\mathcal W(O)'$，取 $B_\delta$ 为 $B$ 沿原时间平移以半宽 $\delta$ 的近似单位平滑。$B_\delta$ 及其伴随保留 $\mathcal D_\infty$，因为平滑后的轨道具有各阶算子范数导数。对充分小的 $\delta$ 以及所有充分小的 $\rho$，$B_\delta$ 与 $\epsilon_\rho(f)$ 对易。事实上原乘法只需半径 $\rho$ 的平面磁窗，时间平移后仍处于 $O$，就连再移至多 $\delta$ 也如此。用 (1) 在 $\mathcal D_\infty$ 取极限。故实 $f$ 下，$\epsilon(f)$ 的闭图对 $B_\delta\oplus B_\delta$ 及其伴随不变。送 $\delta\downarrow0$，得对整个对易代数的从属关系。由磁网局域性，严格类空支撑的两份场在共同光滑域对易；可先分割测试至互相类空的小菱形中。这里只需闭算子从属及两种次序的积均定义，利用有界极分解截断即可。

## 联合 Wightman 函数

(1) 和[磁场能量界](../20261211-ising-kac-fold/modular/energy.md)给出联合温和分布。正能平移谱使相邻实时间插入可分别增加正虚间隙，代价是在相邻处插入 $E_t$。在全部相邻虚差均在开未来锥的管内，逐能带求和，空间虚平移损失由剩余时间阻尼控制，得全纯函数。去掉间隙时沿实变量 Schwartz 测试积分，按 (1) 逐项得原边界值。严格欧氏序处，将每个间隙一分为二，用 (2) 作有界乘积。对固定半径的面读数由 Markov 性它就是相应联合期望，送半径趋零即为分离插入。两种场各自真实、标量，分离核共同欧氏协变，故其无穷小转动式按 $t=i v$ 延为 Lorentz 推进式。由全纯函数在开全实片的唯一性、分布边值及连通群参数积分，得联合 Poincaré 协变。亦可逐项沿用[实时间应力的协变性核验](../20261211-ising-c4-08-even-spectrum/operator.md#协变与守恒的核验)，此处没有张量相位。

纯磁场的真空向量已成各能量图范数的核。因此 $\epsilon$ 的算子协变性在原表示中成立，真空唯一性与循环性也不变。$\epsilon$ 的真空均值为零，分离二点 $K_X(z)>0$，故场非零。对同一点两枚以上实时间能量测试的积，本推导只主张作为独立变量的 Wightman 分布。
