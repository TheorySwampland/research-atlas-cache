# 线段中垂线的完整截锥公式

采用[对数修正线段](line.md)、12 [解析截锥 (1)–(8)](../../../20261212-ising-12-scale-flow/pressure.md)、[逐动量分解 (1)–(8)](../../../20261212-ising-12-scale-flow/cone/fiber.md)、[复热窗 (1)](../../../20261212-ising-12-scale-flow/cone/shift.md)及候选上游。任取实际切线 $X$。以下 $Z_X(S,T)$ 一律为 12 的复热窗压力。$H_d(t)$ 为其[几何主稿 (1)](../../../20261212-ising-12-scale-flow/pressure.md#结论)的向量值解析收缩，实轴范数一。

## 结论

$Q_X=P_X/K_X+E_f$ 沿线段内部延拓到整条中垂线 $v=(1+iT)/2$，$T\in\mathbb R$。令
$$
        A=1+T^2,\qquad d=\tfrac r2\sqrt A,\qquad
             h_T(t)=\log\frac{1+t^2}{1+T^2} .
$$
取 12 逐动量稿的概率
$$
   dp_t(s)=\frac{w_d(s)g(s(1+t^2))ds}
                      {\int w_d(u)g(u(1+t^2))du},\quad
        w_d(s)=\sqrt{2\pi}\,s^{-1/2} e^{-2d^2s},\quad
        g(s)=\int e^{-m^2/(2s)}d\rho_X(m).
$$
则
$$
 \boxed{\begin{aligned}
     4 Q_X\left(r,\tfrac{1+iT}2\right)
         &=\frac A\pi\int_\mathbb R
                         \frac{\|H_d(t)-H_d(T)\|^2}{(t-T)^2}dt\\
         &=\int Z_X(sA,T)\,dp_T(s)
              +\frac A\pi\int_{\mathbb R}
                         \frac{\mathrm{KL}(p_T\Vert p_t)}{(t-T)^2}dt .
 \end{aligned}}                                                      \tag{1}
$$
故每枚非固定切线在这条直线上处处严格正。任何一个半径和一个实 $T$ 取等都迫使整场固定。角变量取 $\theta=\arctan T$ 时，$A\,dt/(t-T)^2=d\phi/\sin^2(\phi-\theta)$，$\phi=\arctan t$。正号是闭段实参数之外的结果，未断言 $Q_X(r,v)$ 对 $0<v<1$ 逐点非负。

## 对数修正沿中垂线

以 $x=\log r,\ f(x)=\log K_X(e^x)$，则
$$
 \boxed{\quad
    4 E_f\left(r,\tfrac{1+iT}2\right)=\frac A\pi\int_{\mathbb R}
       \frac{f(x-h_T(t)/2)-f(x)+h_T(t) f'(x)/2}{(t-T)^2}dt .
       \quad}                                                      \tag{2}
$$
这里 $f'$ 的各阶导数一致有界。对 $E_f$ 的解析延拓可从[全角修正 (3)](../far/point.md#任意切线上的显式修正)的二阶导数式直接定义，将其中 $r^{-2D}F_D''$ 换成 $f''$。沿中垂线 $4v(1-v)=1+T^2$ 为正，故只有实半径。半径在固定比例复邻域中 $K_X$ 无零点，可在实轴用质量 Laplace 上盖控制导数，再以 $K_X$ 在实轴的正下盖取小邻域。于是积分在每个有限 $T$ 附近解析。中点初值用[线段稿 (2)](line.md#过去修正的两份表示)，初导数为零。

证明 (2)。以 $u=x+\tfrac12\log A$，$\ell_t=\tfrac12\log(1+t^2)$，定义
$$
      J(u)=\frac1\pi\int_{\mathbb R}\frac{f'(u-\ell_t)}{1+t^2}dt,
      \qquad
      L(T,u)=\frac1\pi\operatorname{pv}\!\int_{\mathbb R}
                                  \frac{f'(u-\ell_t)}{t-T}dt .
$$
无穷端用对称积分。由 $\operatorname{pv}\int h_T(t)dt/(\pi(t-T)^2)=2/A$，(2) 右侧分部为
$$
                 f'(x)-J(u)-T L(T,u).
$$
确实 $At/((1+t^2)(t-T))=T/(t-T)+(1-Tt)/(1+t^2)$，最后的奇项消失。对 $L$ 在固定 $u$ 沿 $T$ 求导，对 $t$ 作一次分部得
$$
        \partial_T L(T,u)=-\frac{J'(u)+T\partial_u L(T,u)}{A}.
$$
可先将积分变量平移到 $t-T$，原点减常项，无穷端对称成对后作微分。于是沿 $u=x+\tfrac12\log A$ 有
$$
      \frac d{dT}(J(u)+T L(T,u))=L(T,u),\qquad
                 \frac d{dT} L(T,u)=-J'(u)/A .
$$
这给 (2) 右侧二阶导数 $J'(u)/A$，与上述 $E_f$ 的二阶式相同。零点和一阶在零点的值也相同，得 (2)。

## 热波读数

置 $S=sA$ 后，$p_T$ 推前为 $T$ 无关的概率
$$
          d\pi_r(S)=
              \frac{\sqrt{2\pi}S^{-1/2}e^{-r^2 S/2}g(S)dS}{K_X(r)} .
$$
在[单条线段 (1)](../../light/single.md#结论)取 $v=(1+iT)/2$ 并令积分变量为 $S/2$。两槽为互共轭热参数，故
$$
      \frac{4P_X(r,v)}{K_X(r)}
           =\int\frac{2S}{g(S)}
              \mathfrak d_X\left(e^{-(1-iT)m^2/(4S)}\right)d\pi_r(S).
$$
$\mathfrak d_X$ 为质量导数型减实际长度型，两种相反虚部取同一实二次值。再令 $l(S)=S(\log g)'(S)$。由 12 逐动量稿 (5)–(7)，
$$
 \begin{aligned}
  \mathrm{KL}(p_T\Vert p_t)
   &= f(x-h_T(t)/2)-f(x)-\tfrac12 h_T(t)\\
   &\qquad-\int\big[\log g(Se^{h_T(t)})-\log g(S)\big]d\pi_r(S),\\
          -f'(x)/2&=\tfrac12+\int l(S)d\pi_r(S).
 \end{aligned}
$$
代入 (2)，恰好得到 12 复热窗稿 (1) 的二点修正按 $\pi_r$ 积分再加相对熵项。$l$ 和其对数导数有共同界，故在 $T$ 邻域只付 $O((t-T)^2)$，尾部只付 $O(\log(2+|t|))$，换序成立。这证明 (1) 的末式。

## 几何读数

用 12 [逐动量分解 (4)](../../../20261212-ising-12-scale-flow/cone/fiber.md#相对熵的精确余项)。在动量 $s$ 上，$H_d(t)$ 为一份不依赖 $t$ 的横向单位高斯及 $F_s(t)$，乘以下半面外函数
$$
                b_s(t)=\frac{\sqrt{w_d(s)}(1+it)^{1/2}o_s(t)}{O_d(t)} ,
                     \qquad |b_s(t)|^2=\frac{dp_t}{ds}.
$$
这里 $O_d$、$o_s$ 分别为几何和动量两种归一分母，横向单位高斯中的底测度已换成 $ds$。在 $T$ 取平方差，先固定 $s$，把 $b_s(T)$ 提出，剩下标量乘子为 $\theta_s(t)=b_s(t)/b_s(T)$。按[截锥平方差 (1)](../far/cone.md#幂参考与外函数参考的精确差)同一 Poisson 导数证明，
$$
 \begin{aligned}
   &\frac A\pi\int\|\theta_s(t)F_s(t)-F_s(T)\|^2\frac{dt}{(t-T)^2}\\
   &\quad= Z_X(sA,T)+\frac A\pi\int
       \left[\frac{|b_s(t)|^2}{|b_s(T)|^2}-1
                         -\log\frac{|b_s(t)|^2}{|b_s(T)|^2}\right]
                                                 \frac{dt}{(t-T)^2}.
 \end{aligned}
$$
确实 $\theta_s$ 为外函数之比，$\log|\theta_s|$ 仍为边值的 Poisson 积分。由 $\delta_+<1/4$ 的磁质量上盖与 $|O_d(t)|\ge\sqrt{K_X(2d)}$，增长至多为 $C_{s,d,T}(1+|t|)^{1/2+\delta_+}$，严格低于一次，实边平方差可积还需用 $|O_d(t)|\gtrsim_d(1+|t|)^\alpha$，$\alpha>1/2$，来自严格滑动幂。故所引证明适用。最后以 $dp_T(s)$ 积分，各项非负，末项按概率归一恰为相对熵。这证明 (1)。
