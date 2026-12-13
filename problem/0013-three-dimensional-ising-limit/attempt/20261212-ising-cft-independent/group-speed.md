# 能量中心与速度之差的传播积分

采用[相容函数 (1)–(5)](group-shape.md)、[运动律 (1)–(5)](moving-law.md)的全部前提。任一固定颜色数 $c$ 及任一 $\sigma=\pm1$，令 $\psi_s=e^{-i\sigma s\widehat H}\psi$，$\widehat H$ 为总能量的平滑紧支函数，在所用能段及稍大邻域取恒等，按[一阶展开](moving-center.md)延拓。可在带冗余的整个有序空间取任意 $\psi$。以下 $ds/s$ 的可积性对两种时间方向分别成立。

## 外围位置的控制

设 $N=1+\max |x|_\infty$ 取种子位置的实际半径，$v_*=\|[\widehat H,N]\|$ 有限，二阶对易也有界，由[乘积 (2)](word.md)。对任意 $v_*<a<b<\infty$，
$$
  \boxed{\begin{aligned}
        &\int_1^\infty
          \|1_{\{a\le N/s\le b\}}\psi_s\|^2\,\frac{ds}s
                                                    \le C\|\psi\|^2,\\
        &\|1_{\{N/s>a\}}\psi_s\|\longrightarrow0 .
  \end{aligned}}
 \tag{1}
$$
证明时取 $\theta'=\eta^2$，$\eta$ 光滑紧支在 $(v_*,\infty)$ 内，$\theta$ 从零增加至一。则
$$
      i\sigma[\widehat H,\theta(N/s)]
         =s^{-1}\eta(N/s)\,i\sigma[\widehat H,N]\,
                              \eta(N/s)+O(s^{-2}).
$$
这是 Fourier 公式下的一阶展开。可对 $\theta'$ 反演并对 $N/s$ 从零积分，得到 $\theta(N/s)-\theta(0)$ 的被积因子为 $(e^{irN/s}-1)/(ir)$。用 Duhamel 公式移过一次对易，误差由 $C|r|/s^2$ 乘 $\theta'$ 的 Fourier 绝对值控制。最后再移半份 $\eta$ 用同一二阶对易界。与 $\partial_s\theta$ 合并，负主项至少为 $c\,s^{-1}\eta(N/s)^2$。取 $\eta$ 在 $[a,b]$ 严格正，积分给第一式。

为得第二式，取 $v_*<a'<a$。以终点 $s$ 固定的尺度，考察 $0\le u\le s$ 的 $\theta_0((N-a'u)/s)$，其中 $\theta_0$ 从零升到一，导数为光滑平方，支在 $(0,a-a')$。同样的对易展开给沿演化导数至多 $C/s^2$。初始期望由支配收敛趋零，积分得第二式。该式为每个固定输入的强结论。第一式的常数则对任意输入一致。

## 正的主项

给定 $\kappa$ 和任意所需的紧位置及紧能量范围。令 $f_\kappa$ 为[光滑最大值 (1)](group-shape.md)，可在各色分别作再求和。取非负总能量截断 $g$，在所需区为一，支在 $U$ 以下。存在非负光滑紧支相容函数 $G$，在所需范围等于
$$
              g\,\operatorname{Hess}_x f_\kappa[u,u],
                         \qquad u_i=p_i/e_i-x_i ,
$$
且
$$
      \boxed{\qquad
              \int_1^\infty\!
                \langle\psi_s,\operatorname{Pos}_s(G)\psi_s\rangle
                               \frac{ds}{s}\le C\|\psi\|^2 .
                           \qquad}
 \tag{2}
$$

构造如下。因 $m\le e_i$、能量和有界，各项的最大值满足
$$
           c\max|x_i|^2-C\ \le f_\kappa
                                  \le C(1+\max|x_i|^2).
$$
下界用全单点分割。取光滑 $\rho$，在 $f_\kappa$ 较小时为恒等，随后平滑截到零，只在某固定大区间改变。把这个区间放得足够远，使其原像都在 $\max|x_i|>v_*+2$，上方仍有固定界。在更大的位置紧域中选择相容性所需的噪声大小，统一可取至多 $\kappa/10$，上述支撑估计不受影响。令 $A=g\rho(f_\kappa)$，$G=g\chi(f_\kappa)\operatorname{Hess}_x f_\kappa[u,u]$，$\chi$ 为一枚从一到零的非负光滑截断，过渡区可选在同一大区间。则
$$
           \mathcal D F_A=G+E,\qquad F_A=A+\mathcal D A ,
$$
其中 $E$ 有界，支在 $\max|x_i|$ 大于 $v_*+2$ 的固定紧段，见[运动导数 (3)](group-shape.md)。相容性使所有式子可用[运动律 (2)](moving-law.md)。

对 $\langle\psi_s,\operatorname{Op}_s(F_A)\psi_s\rangle$ 积分其导数。端点统一有界，所有换窗跳跃及 $s^{-3/2}$ 误差可和。按[位置局部化](moving-law.md#只保留零阶时的乘积)，$\operatorname{Pos}_s(E)$ 在两端都只读取 $a<N/s<b$，其中 $a>v_*$，至任意次反幂误差。由 (1) 其期望以 $ds/s$ 绝对可积。由 $G\ge0$ 即得到 (2)。可在所取空间紧区内使用任何一份满足 (2) 的较大非负上盖。

## 任意相容读数的修正

给定任一紧支相容 $A$，由[有限 Hessian 控制 (4)](group-shape.md)和 (2)，有一枚非负光滑紧支相容 $G$ 满足 (2)，且
$$
                |\mathcal D A|^2+|\mathcal D F_A|\le G
                     \quad\text{在所有相关位置与能量上}.
 \tag{3}
$$
取足够多枚上述 $G$ 的常数倍之和即可。若 $A$ 在某些互离的空间开区内才非零，还可按[指定区域测试 (5)](group-shape.md)将 $G$ 乘一个在所需闭支撑为一的非负截断，保留 (2)，因 $\operatorname{Pos}_s$ 保序。为在多色空间读同一份只依赖并集数据的 $G$，在构造 (1) 的光滑最大值时可以直接将所有颜色一起计算。这仍是相容函数，且 (2) 的证明原样成立。最后将 $G$ 乘指定互离开区向各色的指派指标，在不满足指派时取零。因 $G$ 在各边界内侧已留固定余量，所得函数光滑，同色近点的合并相容保持，且由未乘指标的 $G$ 支配。

于是
$$
   \begin{aligned}
    \int_1^\infty
        \|\operatorname{Op}_s(\mathcal D A)\psi_s\|^2
                                        \,\frac{ds}{s}
                        &\le C\|\psi\|^2,\\
   |\langle\phi,\operatorname{Pos}_s(\mathcal D F_A)\psi\rangle|
        &\le
          \langle\phi,\operatorname{Pos}_s(G)\phi\rangle^{1/2}
          \langle\psi,\operatorname{Pos}_s(G)\psi\rangle^{1/2}.
   \end{aligned}
 \tag{4}
$$
第一式用[乘积式 (4)](moving-law.md)及 (2)，$O(s^{-1/2})$ 误差按 $ds/s$ 可积。第二式在[正性求和 (1)](moving-law.md)的各组谱表示中用点态不等式和 Cauchy。积分时两端可为不同的演化向量，右端的两个平方都分别有 (2) 的一致控制。

## 一阶修正在演化向量上消失

事实上对每个固定 $\psi$，
$$
               \boxed{\qquad
                  \|\operatorname{Op}_s(\mathcal D A)\psi_s\|
                                     \longrightarrow0 .
                                \qquad}
 \tag{5}
$$
对 $\mathcal D A$ 本身使用[运动律 (2)](moving-law.md)，把算子按演化共轭回固定时刻。它关于 $\log s$ 的导数范数有统一上界，换窗跳跃的总尾趋零。若向量模在发散序列上有正下界，则在一列两两不交、固定对数宽的区间上有一半下界，与 (4) 第一式矛盾。故在求强极限时可将修正后的 $F_A$ 换回 $A$。
