# 较远的角频要求中间模型的实时间通量

**ising-05，Lacia，候选证明。** 用[两次收窄](relay.md)、[移动输入的纵带 (1)](repeat.md)、本端[位置比较 (1)](../sector/comparison.md)、[零时公式 (3)](../boost/limit.md)、[势 (1)](../boost/potential.md)、08 [应力图 (4)](../../20261211-ising-c4-08-even-spectrum/operator.md)和相应候选输入。约定 $M=\log(1/\delta)$，$L\gg M$，$\sigma=\delta L\to0$。本页的假设比仅有位置原子强。

## 频带与结论

沿用[纵带稿](repeat.md)的 $\mathcal Y$、$P,\omega,\chi$ 和[两次换元稿](relay.md)的 $z_\delta(g),e,\xi_{\sigma,A_0}$。假设沿某一列，存在常数 $D,c>0$ 和 $R=R_\delta$ 使
$$
      L^{3/5}\ll R\le M,\qquad
      \int_{R<|v|<DM}
              \|\mathcal Y_{e z_\delta(g)}(v)\|^2\,dv\ge c .
                                                                    \tag{1}
$$
例如任一高于 $M^{3/5}$ 固定幂次的纵频段上若有该下盖，可取 $L=M^{1+\epsilon}$ 且 $\epsilon>0$ 充分小。若 $R/M^{3/5}\to\infty$ 也可先选 $L/M$ 趋于无穷足够慢。

则存在固定 $A_0<\infty$、固定光滑 $0\le\zeta\le1$ 紧支于横轴、实光滑 $0\le\rho_\delta\le1$ 及常数 $c_1,C_1>0$，使 $\operatorname{supp}\rho_\delta\subset\{c_1R\le |v|\le C_1 M\}$，且在**中间网** $X_\sigma$ 上
$$
 \boxed{\quad
      \liminf_\delta \iint
           \rho_\delta(v)\zeta(y)
       \langle \xi_{\sigma,A_0},
               T^M_{vv}(0,v,y)\xi_{\sigma,A_0}\rangle\,dv\,dy >0 .
        \quad}                                                       \tag{2}
$$
这里 $T^M$ 上标表 Minkowski 应力，参数按 $(u,v,y)$ 读。输入在共同固定能带内，$T^M$ 逐点按能带图夹取。在 (2) 中可要求 $\|\rho_\delta^{(n)}\|_\infty\le C_n R^{-n}$。通量的正性只在这一族积分及向量上断言。

## 从纵频到真面能量

固定 $A_0$ 充分大，由[两次换元 (2)](relay.md)及变换的有界性，可将 (1) 中的输入换为 $p_{\delta,A_0}$，下盖例如为 $c/2$。用[移动输入 (1)](repeat.md)，删掉卷积输入的 $|v'|<R/2$ 及 $|v'|>2DM+1$，误差由可积快降核及一致二次上盖支付。故对该稿的 $w=W_{1/L}\xi_{\sigma,A_0}$ 有
$$
     L\sum_j\int_{c_2R<|x|<C_2 M}
                \|A_j(0,x,0)w\|^2\,dx\ge c_3>0                  \tag{3}
$$
对充分小的 $\delta$ 成立。

输入横动量在 $[-C/L,C/L]$。对每个 $x$，去掉输出平移酉后，$A_j(0,x,y)w$ 关于 $y$ 带限于同一段。用 Fourier 窗在该段为一的固定形状卷积核 $L^{-1}\kappa(y/L)$ 读零点，Cauchy 给
$$
   L\|A_j(0,x,0)w\|^2
         \le C_\kappa\int (1+|y|/L)^{-2}
                                \|A_j(0,x,y)w\|^2\,dy .
$$
结合全面上盖，取固定 $C_3$ 充分大，可在右侧只留 $|y|\le C_3 L$ 后保留 (3) 的正下盖。

取实光滑的 $\chi_\delta(x)$ 覆盖上式中的纵带，在该带恒一，支撑宽放固定倍率，值在 $[0,1]$。取 $\zeta(y)$ 同样覆盖 $[-C_3,C_3]$，支持在更大固定区间。两者都可取非负光滑截断的平方。记
$$
                    f_\delta(x,y)=\chi_\delta(x)\zeta(y/L).
$$
$\sqrt{f_\delta}$ 的 Lipschitz 常数趋零，按[位置比较](../sector/comparison.md)得
$$
                    \liminf_\delta
               \langle w,L_{f_\delta}w\rangle>0.                   \tag{4}
$$
此时 $w$ 是最终网 $X_\delta$ 中的共同固定能带输入。纵带宽度可变，比较中的余项只要 Lipschitz 常数趋零。

## 消去势

纵窗在两端分别用宽度可比于 $R,M$ 的光滑阶跃，故
$$
        c_1(f_\delta)\lesssim L/R,\qquad
        c_2(f_\delta)\lesssim \sqrt L\,R^{-3/2} .
$$
这里 $c_j$ 是二阶位置导数的 $L^j$ 范数之和。$xx$ 项直接给这两式，$xy,yy$ 由 $R\le M\ll L$ 可吸收。势稿的高度分割点取 $s=(LR)^{1/4}$，能量有界，得
$$
   |\langle w,\mathcal U_{f_\delta}w\rangle|
      \le C\left(\frac L{sR}
                   +\frac{\sqrt L}{R^{3/2}}(s+\sqrt s)\right)
      \le C' L^{3/4}R^{-5/4}\ \longrightarrow0 .                   \tag{5}
$$
因此 (4) 可换成 $\langle w,T_{00}^M(f_\delta,0)w\rangle$。

## 读回中间网

末次换元 $W_{1/L}$ 把中间坐标 $(u,v,y)$ 送到 $(L^2u,v,Ly)$。最终零时点 $(0,x,y_{\rm fin})$ 对应 $v=x/\sqrt2,\ u=-v/L^2,\ y=y_{\rm fin}/L$。按单位及张量协变，
$$
 \begin{aligned}
 \langle w,T^M_{00}(f_\delta,0)w\rangle
  &=\frac1{\sqrt2}\iint\chi_\delta(\sqrt2 v)\zeta(y)\,
        \langle \xi_{\sigma,A_0},\,
           [T^M_{vv}+2L^{-2}T^M_{uv}+L^{-4}T^M_{uu}]
                      (-v/L^2,v,y)\,\xi_{\sigma,A_0}\rangle\,dv\,dy .
 \end{aligned}
$$
具体最终网的时间切向量搬回为
$(L^{-2}\partial_u+\partial_v)/\sqrt2$，两切向量各自已读入一次长度换元，剩余量纲给 $L^{-1}$，面积元为 $\sqrt2 L\,dv\,dy$。这也可按[推进弱式 (5)](../boost/limit.md#截断的类空图)先在中间网推进再作普通单位变换。

由中间共同紧能带，点型及一次 $u$ 导数配对一致有界。故删去带 $L^{-2}$ 和 $L^{-4}$ 的项，并把 $u$ 置零，总代价为 $O((M+M^2)/L^2)$。取 $\rho_\delta(v)=\chi_\delta(\sqrt2 v)$ 即得 (2)。

**限制**　(2) 的中间波来自固定源上一次真实光线荷，逐个固定光线位置的真空极限仍不能直接处理长度趋于无穷的积分。另一方面，(1) 要求在给定下端以上有质量。已经知道的定宽窗消失没有给出该下端。
