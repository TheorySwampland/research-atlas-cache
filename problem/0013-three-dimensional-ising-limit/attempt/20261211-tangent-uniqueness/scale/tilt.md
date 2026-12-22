# 一条零场场切线决定整族齐次正场的极限

取题面固定正窗 $\psi$，用 $a_R=(\operatorname{Var}\sum_i\psi(i/R)\sigma_i)^{-1/2}$ 归一磁场 $X_R(f)=a_R\sum_i f(i/R)\sigma_i$。这里 $a_R$ 只在本页是归一常数。采用[主稿的全尺度平方泡比较](../paper/statement.tex)，$a_R\asymp b_R$。

**结论。** 若沿一列实半径 $R\to\infty$，零场 $X_R$ 依律收敛到 $X$，则对每个 $t>0$，真实均匀磁场 $h=t a_R$ 下 $X_R$ 的局部场律和全部混合矩沿原列收敛，极限只依赖 $X,t$。对应的[正场动量概率](spectrum.md) $\pi_{t a_R}$ 也沿原列收敛，极限记作 $\pi_{X,t}$。因此
$$
 \begin{aligned}
 &\text{题面全场极限唯一}\\
 &\quad\Longrightarrow\quad \pi_h\text{ 在 }h\downarrow0\text{ 有唯一极限}\\
 &\quad\Longrightarrow\quad \text{题面二点极限唯一}.
 \end{aligned}                                                       \tag{1}
$$
两箭头都不需要预设场指数存在。第一箭头不把有场的无限体积极限与零场切线的有限体积倾斜直接交换。第二箭头已由[正场谱 (13)–(14)](spectrum.md)证明。

## 远处背景的费用

给定 $f\ge0$ 光滑，紧支于 $[-A,A]^3$，取 $L\ge2A+1$。均匀场下的对数矩母函数与仅在 $Q_{LR}$ 中施加背景后的对应函数记作
$$
 U_R(t,f)=\log E_{t a_R} e^{X_R(f)},\qquad
 U_{R,L}(t,f)=
 \log\frac{E_0 e^{X_R(f+t\mathbf1_{[-L,L]^3})}}
                  {E_0 e^{t X_R(\mathbf1_{[-L,L]^3})}}.
$$
对 $0<\delta\le1$，有
$$
     0\le U_R(t,f)-U_{R,L}(t,f)
             \le C_{t,f}[\delta^{1/5}+(L\delta^2)^{-1}].          \tag{2}
$$
先在两边都补 $\delta a_R$ 的均匀正场。由 GHS，单点磁化改变量至多 $m(\delta a_R)$，故对 $f$ 的剂量积分使每边费用至多 $C_f R^3 a_R m(\delta a_R)\lesssim_f\delta^{1/5}$，用[正场估计](../field/positive-field.md)。有了该正背景，给大盒外补场的费用由 GHS 上盖为
$$
 t a_R^2 \sum_i f(i/R)\sum_{j\notin Q_{LR}}\Gamma_{\delta a_R}(i,j)
 \le \frac{C_{t,f}R^3a_R^2}{LR}
                            \sum_z |z|\Gamma_{\delta a_R}(z).
$$
由于 $m(\delta a_R)\lesssim\sqrt{q(R)}$，[切面一阶矩](../core/surface.md)使末式至多 $C_{t,f}/(L\delta^2)$。这些外场比较可先加有限支撑的场再耗尽，利用任意附加场中的远边界影响受零场上盖。取 $\delta=L^{-5/11}$ 即有一致趋零的误差。相同证明允许把 $[-L,L]^3$ 换成任一包含该盒的有界域，要求域的指标可在磁二点范数中以光滑窗逼近。

固定 $L$ 后，锐窗用平滑包络逼近。边界层体积分数 $O(\epsilon)$ 时，误差的方差由行和上盖为 $C_L(\epsilon+1/R)$，且 Wick 上界给所有固定强度指数矩的一致界。故
$$
 \lim_R U_R(t,f)
     =\lim_{L\to\infty}
        \log\frac{E e^{X(f+t\mathbf1_{[-L,L]^3})}}
                         {E e^{t X(\mathbf1_{[-L,L]^3})}} .
$$
左右极限的存在都由 (2) 和固定 $L$ 的收敛夹逼得到。由 GKS，正背景下带任意实符号磁窗 $k$ 的指数矩不超过把 $k$ 换成 $|k|$ 后的指数矩。这可逐站展开指数并用各自旋积的均值非负证明。正窗的对数矩母函数又由
$$
     m(t a_R) a_R\sum_i |k(i/R)|
              +\frac{a_R^2}{2}\sum_{i,j}|k(i/R)|G(i-j)|k(j/R)|
$$
上盖，在固定 Schwartz 有界族中一致有界。有限组非负测试的联合矩母函数全纯且复紧集上一致有界，在非负剂量集内的收敛唯一确定其整个极限。以非负窗作差给实测试，局部紧性由上述二次界与 Hermite 基负阶范数得到。因此对应有场局部场律及矩均确定。

## 恢复频率密度

定义 $M_R(t)=R^3 a_R m(t a_R)$、正测度
$$
   D_{R,t}=R^3 a_R^2\sum_z \Gamma_{t a_R}(z)\,\delta_{z/R},\qquad
                D_{R,t}(\mathbb R^3)=M_R'(t).
$$
在正 $t$ 的紧区间，$M_R,M_R'$ 上下有界且离开零，见[正场谱 (3)](spectrum.md)。$M_R$ 的极限由任一积分非零的光滑磁窗之均值决定。由切面估计，$D_{R,t}$ 的一阶空间矩一致有界。对紧支光滑 $f,g$，
$$
 \operatorname{Cov}_{t a_R}(X_R(f),X_R(g))
 =\int \left[R^{-3}\sum_i f(i/R)g(i/R+x)\right]\,D_{R,t}(dx).
$$
中括号一致收敛到相应积分，而这些平移卷积决定任意有限测度，故 $D_{R,t}$ 弱收敛至只依赖 $X,t$ 的 $D_{X,t}$。

沿场强平方的正 Laplace 表示给出任意固定 $j\ge1$ 的
$$
       |\partial_t^j\Gamma_{t a_R}(z)|
            \le C_j t^{-j}\Gamma_{t a_R/2}(z).
$$
见[当前量的删簇表示][deletion]。因此 $D_{R,t}$ 的各阶 $t$ 导数的全变差及绝对一阶空间矩在正 $t$ 紧集上一致有界。Fourier 变换及其 $t$ 导数在 $(t,k)$ 紧集上一致收敛。这可以逐阶用差商和下一阶导数界证明。写 $M_X(t)=\lim_R M_R(t)$，$M_X'(t)=D_{X,t}(\mathbb R^3)$。

用正场谱稿的半径 $R(h)=(h m(h))^{-1/3}$，有 $R(t a_R)/R=[t M_R(t)]^{-1/3}$。注意先在固定 $k$ 求导，再代入动量，得到
$$
  \pi_{X,t}(v)=
  -\frac{t}{2 M_X'(t)}
    \left.\partial_t\widehat D_{X,t}(k)\right|_{k=(t M_X(t))^{1/3}v}.
                                                                    \tag{3}
$$
这就是 $\lim_R\pi_{t a_R}(v)$，收敛在正 $t$、有界 $v$ 的紧集上一致。由[正场谱 (1)](spectrum.md)亦有 $L^1$ 收敛。若全场极限唯一，取 $t=1$ 即得 (1) 第一箭头。事实上 $a_R$ 连续且趋零，因而覆盖全部充分小的正数，任一 $a_{R_j}\downarrow0$ 必可选在发散半径上。若 $X$ 旋转不变，则 (2) 中以旋转后的域同样耗尽，可知相应的有场极限、$D_{X,t}$ 和 $\pi_{X,t}$ 也都旋转不变。

## 只在一小段正频率上比较

每个 $\pi_{X,t}$ 限制于正对角射线 $v=(u,u,u)$，$u>0$，都是实解析的。更一般地，在全部坐标非零处它是实解析函数。以下给出理由，避免把每个 $t$ 下 $\widehat D_{X,t}$ 的解析性直接传给其导数。

对 $\widehat D_{R,t}(k)$，任一正 $t$ 紧区间上有一致的单变量复邻域界。场强 $t$ 用上述正 Laplace 表示，允许 $\operatorname{Re}t^2$ 大于正的固定数，取模后由相应实场的行和支付。任一非零动量坐标 $k_i$ 用[正场谱 (11) 之后的单向转移](spectrum.md)，其表示中的分母为 $(1-\lambda)^2+2\lambda(1-\cos(k_i/R))$。在远离该坐标零点的固定实紧区间上逐段取足够小的复邻域，使实部下界为 $(1-\lambda)^2+c\lambda/R^2$。其余坐标和场保持实值，于是逐项上盖由同阶实频率行和支付。这给出了四个变量分别复化时的统一有界性。

在对应小实矩形对四变量作张量 Chebyshev 展开。只在最大指标那一项的坐标取 Bernstein 椭圆，系数即有 $C e^{-c\max_j n_j}$ 的共同上界。故可在稍小的四个复邻域同时绝对收敛，并逐项微分。取极限给出 $\partial_t\widehat D_{X,t}$ 在所需区域的实解析性，(3) 固定 $t$ 后即得断言。

因此若 $\pi_h(v)$ 在任一开卦限中某个正体积的固定有界频率集上逐点有极限，紧性、解析延拓及逐坐标翻号对称性使所有极限密度一致。若另用零场切线的旋转不变性，则只需在一条正对角射线上取任意在 $(0,\infty)$ 内有聚点的频率集。例如可以取 $u=1+1/n$。该条件足以选定二点，由全场唯一性也能反推。这里尚未证明这一组读数本身有极限。

[deletion]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-thermal-crossover/work/current-deletion.md
