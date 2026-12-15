# 去掉径向放大后的逐站稳定性

沿用[稳定余量](majority-stability.md)的 $M,\lambda,\phi,g,\theta,x,t,H,E_0,\alpha_c,\delta$。本页取题定格点上的 $\rho_i=R^{-3} f(i/R)$，$f$ 固定非零非负光滑紧支，保留正支撑。使用[过线隙 (6)–(7)](majority-feedback.md#真实格点的统一谱隙)的二点输入。常数一致于全部充分大的实 $R$ 及 $0<c\le c_*$，$c_*<\infty$ 任意固定。这里不需要 $u_\phi$ 有统一正下界。

## 结论

记概率 $\pi_i=x_i^2,\ \nu_i=\phi_i^2$。令
$$
           K_{ij}=\frac{H_{ij}x_j}{\theta x_i}
                   =\frac{\Gamma_{ij}(h)h_j}{m_i(h)},
       \qquad P_{ij}=\frac{M_{ij}\phi_j}{\lambda\phi_i}.
$$
$K$ 以 $\pi$ 可逆且行和小于一，$P$ 以 $\nu$ 可逆且行和为一。对数质量形变 $\rho_i(\tau)=\rho_i e^{\tau v_i}$ 下，以点表在零处微分。取 $A=\log\Theta_c(\rho)$，$B=\log\lambda(\rho)$。有
$$
 \boxed{\quad
    \dot A=E_\pi v,\qquad
    \dot{\log h}=(I-K)^{-1}(v-E_\pi v),\qquad
    \|\dot{\log h}\|_{L^q(\pi)}
        \le C_f\|v-E_\pi v\|_{L^q(\pi)} \quad (q=2,\infty).
    \quad}                                                        \tag{1}
$$
虽然全逆算子的二次范数可以随 $\delta^{-1}$ 增长，真实的形变方向没有这项损失。更精确地，
$$
 \begin{aligned}
 \sup_i|x_i/\phi_i-1|&\le C_f\delta,\\
 |\dot A-\dot B|&\le C_f\delta \sqrt{\operatorname{Var}_\nu v},\\
 \operatorname{Var}_\pi v\le\ddot A&\le C_f\operatorname{Var}_\pi v,\qquad
 |\ddot A-\ddot B|\le C_f\delta\operatorname{Var}_\nu v .
 \end{aligned}                                                     \tag{2}
$$
下文给出逐站首项及物理伸缩的后果。

## 带一枚固定格点的四阶量

写 $w_i=\sqrt{\rho_i}x_i$，用 $\mathscr T$ 表直接对原格磁化权定义的负四阶累积量，即前稿 $T(a,b,d,e)$ 将四个向量各乘 $\sqrt\rho$ 后的形式。置 $\mathscr T_i(w^3)=\mathscr T(\mathbf1_i,w,w,w)$，$\mathbf1_i$ 为单站，$w^3$ 表三个相同的槽。对任何满足 $w_i\asymp_f\rho_i$ 的表，在整个活动集上有
$$
                0\le\mathscr T_i(w^3)\le C_f\mathscr T(w^4).        \tag{3}
$$
证明只用零场平移、逐项非负和[四次根的三角不等式](majority-feedback.md#四次根控制方向改变)。将任意 $i$ 移到一枚固定正平台盒 $D_R$ 内的任意 $j$，$|D_R|\gtrsim_f R^3$。同时平移的三个窗都被 $C_f R^{-3}$ 乘一枚统一大盒的指示权 $a$ 上盖，这里将 $R^{-3}$ 计入 $a$。故对 $j$ 平均后，$\mathscr T_i(w^3)\le C_f\mathscr T(a^4)$。大盒可由 $w$ 的正平台有限次格平移覆盖，份数不随 $R$ 增长。由四次根三角不等式与平移不变性，得 (3)。该证明适用于极大方向和 Perron 方向，因为二者都与 $\sqrt\rho$ 逐项可比。

由[过线等式](majority-stability.md#真实场上的逐站余量)中 $y_j$ 的共同上盖，$c\asymp\sum_j y_j^2$，故
$$
      t^2 V_x\asymp\sqrt{c/u_x},\qquad
                 u_x\asymp_f u_\phi,\qquad
                 \delta\asymp_f\sqrt{c\,u_\phi}.
$$
在[稳定稿 (5)](majority-stability.md#真实场上的逐站余量)取单站测试并用 (3)，得最重要的逐站估计
$$
  0\le(Mx-\theta x)_i\le(E_0 x)_i
   \le \tfrac12 t^2\sqrt{\rho_i}\,\mathscr T_i(w^3)
   \le C_f\lambda\delta\,x_i .                                    \tag{4}
$$
因 $E_0$ 逐项非负且对称，二次算子范数也至多 $C_f\lambda\delta$。

## 两个方向和逆阵

置 $z_i=x_i/\phi_i$，已有 $z_i\asymp_f1$。由 (4)，$\|(I-P)z\|_\infty\le C_f\delta$。而 $P_{ij}\ge a_f\nu_j$，故 $P$ 使最大值与最小值的差缩小到原来的至多 $1-a_f$ 倍。由 $\sum_i\nu_i z_i^2=1$ 得 $\|z-1\|_\infty\le C_f\delta$。结合 (4) 得
$$
 \begin{aligned}
 \|K-P\|_{\infty\to\infty}+\|K-P\|_{L^2(\pi)\to L^2(\pi)}
          &\le C_f\delta,\\
 0\le b_i:=1-\sum_j K_{ij}\le C_f\delta,\qquad
                     E_\pi b&\asymp_f\delta .                      \tag{5}
 \end{aligned}
$$
第一行由逐站差代入两个定义并将 $E_0$ 按行与二次范数估计，第二行下盖是[稳定稿 (7)](majority-stability.md#任意固定水平)。

由[反馈方程](feedback.md#不用斜率符号的保序)和包络公式，$\dot A=E_\pi v$，$r=\dot{\log h}$ 满足 $(I-K)r=v-E_\pi v$。特别
$$
                         E_\pi(br)=0 .
$$
写 $r_0=r-E_\pi r$。于是 $|E_\pi r|\le C_f\|r_0\|_{L^2(\pi)}$，且 $\|r\|_\infty\le\max r-\min r$。在 $\delta$ 充分小时，写
$$
            (I-P)r=v-E_\pi v+(K-P)r .
$$
右侧以 $\nu$ 均值为零。对二次范数用 $P$ 的统一谱隙，先控制 $\|r-E_\nu r\|_{L^2(\nu)}$，由 $\pi\asymp\nu$ 及上述均值估计控制 $\|r\|_{L^2(\pi)}$。对上确界用同一矩阵的振幅收缩。两种范数下均能吸收 (5) 中 $C_f\delta$ 的误差。若 $\delta$ 大于固定常数，二次界由[稳定稿 (2)](majority-stability.md)直接得到。此时 $K^3_{ij}\lesssim_f\pi_j$，因为 $K_{ij}\le C_f M_{ij}x_j/(\lambda x_i)$，三步卷积按[过线隙稿 (6)](majority-feedback.md#真实格点的统一谱隙)的证明。用
$r=(I+K+K^2)(v-E_\pi v)+K^3r$
便给上确界。这证明 (1)。

对 $P$ 记 $r_*=(I-P)^{-1}_{\nu^\perp}(v-E_\nu v)$，下标表示只在 $\nu$ 均值零的子空间取逆。由 (1)、(5) 和 $P$ 的谱隙，
$$
          \|r-E_\nu r-r_*\|_{L^2(\nu)}
                      \le C_f\delta\sqrt{\operatorname{Var}_\nu v}.
$$
另一方面 $\pi_i$ 正比于 $h_i^2/\rho_i$，故
$$
     \ddot A=2\langle v-E_\pi v,r\rangle_\pi-\operatorname{Var}_\pi v .
$$
$K$ 在 $L^2(\pi)$ 中半正定，给下界，(1) 给上界。对线性 Perron 问题，在 $G(\sqrt\rho\,\phi)=\lambda(\sqrt\rho\,\phi)/\rho$ 上逐站微分，得 $\dot B=E_\nu v$，$\partial_\tau\log(\sqrt{\rho_i}\phi_i)=r_{*,i}+\tfrac12E_\nu v$。因此 $\ddot B$ 有相同公式，代入 $\nu,r_*$。结合两份概率的逐项相对误差与上一式，得到 (2)。


## 小水平的逐站首项

令 $w_*=\sqrt\rho\,\phi$，定义
$$
     q_i=\frac{\sqrt{\rho_i}\,\mathscr T_i(w_*^3)}
                    {\phi_i\lambda^2 u_\phi},\qquad
     \Psi=(I-P)^{-1}_{\nu^\perp}(1-q).
$$
有限表非零正源的 $u_\phi>0$ 由[Lee–Yang 乘积](majority-feedback.md#一维读数的锐首项)保证。由 (3)，$0\le q_i\le C_f$，且 $E_\nu q=1$。于是
$$
 \boxed{\qquad
     x_i/\phi_i=1+\delta\Psi_i+O_f(\delta\sqrt c),\qquad
      \partial_\tau\log u_\phi=-4\langle \Psi,v\rangle_\nu .
       \qquad}                                                     \tag{6}
$$
第一式在 $c\downarrow0$ 时逐站一致，第二式对当前质量表为精确等式。

确实，按[稳定稿 (3)](majority-stability.md#真实场上的逐站余量)中的正测度，$t^2a=O(\sqrt c)$ 于全部谱支撑。比较 $(1+t^2 a)^{-1}$ 的一次余项得
$$
      (Mx-\theta x)_i
        =(1+O(\sqrt c))\,\frac{t^2}{6}
                          \sqrt{\rho_i}\mathscr T_i(w^3).
$$
由逐项相对比较 $x/\phi=1+O_f(\delta)$、$\mathscr T$ 逐项非负、[小水平公式](majority-stability.md#小水平的常数二)及 $\delta=\sqrt{2cu_\phi/3}(1+O_f(\sqrt c))$，右端为 $\lambda\phi_i\delta q_i(1+O_f(\sqrt c))$。代回 $z=x/\phi$ 的方程有 $(I-P)z=\delta(1-q)+O_f(\delta\sqrt c)$。$\nu$ 均值由 $E_\nu z^2=1$ 给 $E_\nu z=1+O_f(\delta^2)$，用振幅收缩便得第一式。对 $\mathscr T(w_*^4)/\lambda^2$ 直接微分，上一节的 Perron 方向导数给
$$
        \partial_\tau\log u_\phi
              =4\langle q-1,r_*\rangle_\nu ,
$$
由可逆性得第二式。这里没有对渐近展开的余项形式求导。

## 物理伸缩的累计约束

写 $D=R\partial_R$，$A(R)=\log\theta_R(f)$，$B(R)=\log\lambda_R(f)$。有
$$
 \boxed{\qquad
        |D(A-B)|+|D^2(A-B)|\le C_f\delta_c(R,f).
        \qquad}                                                    \tag{7}
$$
在固定活动集上取 $v_i=D\rho_i/\rho_i$。$\sum_i\rho_i v_i^2+\sum_i|D^2\rho_i|\le C_f$。第一项用非负光滑窗的 $|\nabla f|^2\le 2\|D_x^2 f\|_\infty f$，沿最陡方向作二阶上界即可。因 $\nu_i\asymp\rho_i$，(2) 给一阶与二阶的线性路径部分。真实路径的二阶导数另有 $\sum_i(\pi_i-\nu_i)D v_i$，用 $|\pi_i-\nu_i|\le C_f\delta\,\rho_i$ 即得。

为含零站也说明传递。在固定 $R$ 的小邻域中取一张足够大的有限站表，把 $f$ 换成 $f+\epsilon\zeta$，其中 $\zeta$ 为固定稍大盒的光滑正包络，可直接在此表的每一站加 $\epsilon R^{-3}$。取表包住该邻域全部活动站，其余站不参与。全部常数只需固定支撑上盖、权上盖、一只固定内盒上的正下界及上述两个求和界，所以一致。令 $\epsilon\downarrow0$。零场谱半径可用 $D_\rho G$ 的单特征值表示，避免对平方根的零坐标求导。反馈解用 $h-D_\rho m(h)/\theta=0$，零行给单位主块，活动块由严格谱隙可逆，过线方程的剩余标量导数由包络给 $-\sum_i \rho_i m_i^2/(2\theta^2)<0$。所以固定半径处的函数值与前两阶导数连续到零权。得 (7)。

严格地说，上述标量导数是对
$P(h)-\sum_i h_i^2\theta/(2\rho_i)=c$
消去 $h$ 后再对 $\theta$ 求导，零权处先代入 $h_i=\rho_i m_i/\theta$ 以作光滑延拓。

由[过线隙稿 (8)](majority-feedback.md#从正反馈读回尺度下降)，在[原格平方和稿](majority-budget.md)的逐点 Yukawa 输入下有
$$
     \int_t^T
       \big(|D(A-B)|^4+|D^2(A-B)|^4\big)\frac{dR}{R}
      \le C_f c^2\left[1+\log_+\frac{tG(\lfloor t\rfloor e_1)}
                                      {T G(\lfloor T\rfloor e_1)}\right].
                                                                    \tag{8}
$$
将区间分为二幂段，按相同的段内相对半径求和后积分即可。首尾不足一段时用固定倍率比较。若不用该角向误差率，则可用[平方和稿末节](majority-budget.md#不取格点误差率的版本)的附加线性余项。式 (7)–(8) 控制相对零场的运动，尚未控制两枚不同形状正窗之间的长期漂移。
