# 固定动量盘上磁质量零点的无条件入口

采用[磁源的共同算子图 (1)–(2)](source-graph.md)、[高斯重权 (2)–(4)、(8)](source-shift.md)、[光向误差 (1)](source-cone.md)，10 [梯度热流 (1)–(4)][heat]，05 [单磁等距 (3)–(5)][spin]、[实时间波的远尾 (2)][tube]，t16w [磁质量 (1)][spectrum]及 t16v [刚体推进 (2)][boost]和所列候选前提。固定一条实际磁切线 $X$，所有常数可取对切线一致。这里无条件只指不用历史上盖、不假设二点指数存在。未作全链复核。

## 结论

取水平动量 $\mathbf p=(p_1,p_2)$，$P=P_1$。平移磁点的相位为 $e^{i\mathbf p\cdot y}$。单磁谱采用
$$
        \frac{d^2\mathbf p\,d\rho_X(m)}{E},\qquad
          E=(|\mathbf p|^2+m^2)^{1/2},\qquad
              K_X(l)=\frac{2\pi}{l}\int e^{-lm}d\rho_X(m).
$$
在标记位置送回原点的水平酉 Fourier 表示中，令 $I(\mathbf p)$ 是 05 [单磁梯度等距 (3)][spin]。磁波系数 $f(\mathbf p,m)$ 的梯度像为 $I(\mathbf p)f(\mathbf p,\cdot)$；其值域在梯度闭像的纤维内。以 $T$ 为这个闭像上的压缩位置平方，$\zeta=(1+T)D U_1$ 是无穷远源。设
$$
    W_{a,s}=e^{aP-a^2s} e^{-sT}\zeta=D q_{a,s},\qquad
       b_{a,s}(\mathbf p)=
          \langle I(\mathbf p) f,\widehat W_{a,s}(\mathbf p)\rangle ,
$$
$f(m)$ 为偶 Schwartz 函数，内积右线性。令
$$
       G_s(x)=\frac1{4\pi s}e^{-|x|^2/(4s)},\quad
       b^0_{a,s}(\mathbf p)=\overline{f(0)}G_s(\mathbf p-2as e_1),
       \quad N_X(a)=\frac1{a K_X(a)}.
$$
任取固定 $L>0$，$a$ 充分大，$a^{-2}\le t\le L/a$，则
$$
 \boxed{\quad
       \|b_{a,t}-b^0_{a,t}\|_{L^1(d^2\mathbf p)}
       +\sqrt t\,\|b_{a,t}-b^0_{a,t}\|_{L^2(d^2\mathbf p)}
           \le C_L\,\mathcal P(f)\sqrt{t N_X(a)}(1+|\log t|).
       \quad}                                                       \tag{1}
$$
$\mathcal P$ 是有限阶 Schwartz 半范数。特别在**任一固定有界动量中心** $2at e_1$，将 $\mathbf p=2at e_1+\sqrt t\,x$，则 $t b_{a,t}(\mathbf p)$ 在一次、二次空间趋于 $\overline{f(0)}G_1(x)$，误差至多 $C_L\mathcal P(f) a^{\beta-1}(1+\log a)$。这先固定实际切线的长度单位，动量中心允许沿列任意变化，且不需位移差有界。没有把 $t$ 放到固定正区间。

## 一枚不随动量变的质量窗

写 $v(\mathbf p)=I(\mathbf p) f$。对动量盘 $|\mathbf p|\le R$，可按 05 [远尾 (2)][tube]得到弱导数及如下局部上盖，取 $j=2,4$，$0<s\le1/2$，$\mathbf p_0$ 任意，
$$
     \big\|\mathbf1_{|\mathbf p|\le R}
        e^{-|\mathbf p-\mathbf p_0|^2/(8s)}
                   \nabla_{\mathbf p}v\big\|_{L^j}
         \le C_R\mathcal P(f)\,s^{1/j}(1+|\log s|).
                                                                    \tag{2}
$$
$C_R$ 可取固定多项式。确实，先将 $v$ 乘在稍大盘内等于一、紧支于 $|\mathbf p|\le R+2$ 的光滑 $\chi$。这个梯度来自一枚实时间 Schwartz 磁波。可在正能谱上取 $\chi(\mathbf p)f(\sqrt{E^2-|\mathbf p|^2})$，向锥外作 Schwartz 延拓。例如 $u\mapsto f(\sqrt u)$ 是正半轴的 Schwartz 函数，先用半线光滑延拓并在 $u<-1$ 处截断，再取 $u=E^2-|\mathbf p|^2$。对所需有限阶可保持全部 Schwartz 半范数为 $C(1+R)^N\mathcal P(f)$。取逆 Fourier 对应的梯度 $v^\vee_\chi$，由远尾稿有
$$
              \|\mathbf1_{d\le|y|\le2d}v^\vee_\chi\|_2
                       \le C_R\mathcal P(f)d^{-2}\quad(d\ge1).
$$
紧盘用原能量范数。在 $d\le s^{-1/2}$ 各档，$y v^\vee_\chi$ 的一次范数至多 $C_R\mathcal P(f)$，故位置导数在动量侧的上确界仅付这个代价。余档的动量 $L^j$ 代价按上确界和 Plancherel 插值至多 $C_R\mathcal P(f)d^{-2/j}$。分别求和得 (2)。

记 $\Pi$ 为梯度闭像正交投影，它与水平动量强对易。有
$$
                        \Pi\,\partial_{p_i} v=0                     \tag{3}
$$
在任意紧动量盘上成立。具体对紧支 $\chi v$，来自磁波 $\psi$ 的梯度，真面推进给 $D^* y_i D\psi=J_i\psi$。可先与正高度预测的梯度核作配对，将 $J_i$ 放在该核上，另一端只需 $y_i D\psi$ 二次可积和 $\psi$ 有 $J_i$ 图。前者已由 (2)，后者由标量质量谱上 $J_i=-i E\partial_{p_i}$。这些预测梯度在闭像中稠密。于是
$$
                 \Pi(-i\partial_{p_i})(\chi v)
                         =-i(\partial_{p_i}\chi)v ,
$$
因为梯度内积在磁波上用 $d^2\mathbf p\,d\rho_X$，恰好消去 $E$。在盘内 $\chi=1$ 即得 (3)。重要的是 $f$ 只读质量，未把 $I(\mathbf p)$ 当作常等距。

## 初值的磁标定

在每个 $s>0$，$u(\mathbf p,m)=I(\mathbf p)^*\widehat W_{a,s}(\mathbf p)$ 是 $q_{a,s}$ 的单磁系数。确实单磁张成对 $A$ 和平移约化，梯度等距给所写投影。由[磁核 (1)](source-graph.md)与本页相位约定，
$$
            \int u(\mathbf p,m)d\rho_X(m)=G_s(\mathbf p-2as e_1).
                                                                    \tag{4}
$$
用 $\xi(\varphi)$ 配对 $A q_{a,s}$ 时读到 $\int\varphi(y)e^{-s|y|^2-2ias y_1}\,d^2y$，这就是右端对 $e^{-i\mathbf p\cdot y}$ 积分。左端在动量紧集上可积，因为 $\int E |u|^2\,d^2\mathbf p\,d\rho_X$ 有限而 $\int E^{-1}d\rho_X$ 在动量上局部可积。故按分布及几乎处处均成立。

对 $a$ 固定，取 $s\downarrow0$。由统一质量上盖与 $f$ 的偶光滑性，
$$
  \int\frac{|f(m)-f(0)|^2}{E}d\rho_X(m)
                                      \le C\mathcal P(f)^2 .
$$
因此 $|b_{a,s}-b^0_{a,s}|$ 用 (4) 和 Cauchy 由 $C\mathcal P(f)(\int E|u|^2d\rho_X)^{1/2}$ 上盖。对 $\mathbf p$ 积分时，把 $e^{|\mathbf p-2as e_1|^2/(8s)}$ 放进平方，另付 $C\sqrt s$。[高斯重权 (2)](source-shift.md)及[共同图 (2)](source-graph.md)在 $a\sqrt s\le1$ 给
$$
       \|A e^{|\mathbf P-2as e_1|^2/(8s)}q_{a,s}\|
                         \le C/g_X(1/\sqrt s).
$$
两因子之积至多 $C s^{(1-\beta)/2}\to0$。故在一阶分布意义及热核初值的质量意义下，$b$ 与 $b^0$ 有共同初值 $\overline{f(0)}\delta_0$。这一步没有让 $f=1$ 作为普通质量向量进入 $I$。

## 标量热方程

由 10 [热流 (4)][heat]，标记空间内 $W=W_{a,s}$ 满足
$$
              \partial_s W+T W+2a\Pi\partial_{p_1} W=0 .
$$
以下对 $W$ 在动量侧省略帽子。局部以 $\psi(\mathbf p)v(\mathbf p)$ 测试，$\psi$ 光滑紧支。该向量由实时间波给出，在 $T$ 型域内。由 (3) 得 $\partial_{p_i} b=\langle v,\partial_{p_i}W\rangle$，一次漂移和二阶型中的标量梯度项都可直接转移到 $b$。其余为
$$
 \boxed{\qquad
    (\partial_s+2a\partial_{p_1}-\Delta_{\mathbf p}) b_{a,s}
                  =-\langle\nabla_{\mathbf p}v,\nabla_{\mathbf p} W\rangle .
      \qquad}                                                       \tag{5}
$$
按两坐标内积求和。注意右侧的一份梯度在闭像外，未将其当成零。

令 $\chi$ 在 $|\mathbf p|\le 2L+1$ 内为一，在 $|\mathbf p|>2L+2$ 外为零。右侧乘 $\chi$，再加入
$$
     (2a\partial_{p_1}\chi-\Delta\chi)b
                            -2\nabla\chi\cdot\nabla b
$$
即得 $\chi b$ 的全空间源。以 $X_s=\mathbf p-2as e_1$，定义
$$
       Z_s=\| e^{|X_s|^2/(8s)}\nabla_{\mathbf p}W\|_2 .
$$
由[高斯能量 (8)](source-shift.md)，
$$
 \int_l^{2l} Z_s^2\,ds
         \le C\begin{cases}
              N_X(a)/l,& l\ge a^{-2},\\
              l^{-1/2-\beta},& l<a^{-2},\quad l\le1 .
             \end{cases}                                           \tag{6}
$$
确实若 $F=e^{|X_s|^2/(8s)}W$，则 $Z_s\le\|y F\|+\||X_s|F\|/(4s)$，均受该能量上盖控制。第一段用[光向误差 (1)](source-cone.md)的首项，第二段用 $a\sqrt l\le1$ 后的单位尺度共同图。在 $l$ 与 $a^{-2}$ 可比时，第二段保留真实 $g_X(1/\sqrt l)$，由单位上盖仍可用 $C N_X(a)/l$。

对 $s\le t\le L/a$，$\nabla\chi$ 的支撑与 $2as e_1$ 相距至少一，故截断微分的两项按 (6) 和 $W$ 的高斯权费用比 $a$ 的任意指定负幂小。以下只写主源 $B_s=-\chi\langle\nabla v,\nabla W\rangle$。由 (2) 得
$$
       \|B_s\|_1\le C_L\mathcal P(f)\sqrt s(1+|\log s|) Z_s,\qquad
       \|B_s\|_{4/3}\le C_L\mathcal P(f)s^{1/4}(1+|\log s|) Z_s .
                                                                    \tag{7}
$$
截断项也可按这两个范数计算，$\nabla b$ 用 $\|v\|$ 和 $\nabla W$，$b$ 只需 $W$。与 (7) 相比多出 $C_L(1+a)e^{-c/s}$ 及固定负幂，故有前述结论。

## 时间积分

用平移的普通高斯半群解 (5)。先从 $\epsilon>0$ 积分，初值按 (4) 后的一次逼近传递到零。各档的源可积性由下文界给出。
在 $l\ge a^{-2}$，(6)、(7) 给 $[l,2l]$ 上源的一次时间、一次空间代价 $C_L\mathcal P(f)\sqrt{l N_X(a)}(1+|\log l|)$。在 $l<a^{-2}$，将 (6) 第二段的上盖保留为 $C l^{-1/2}/K_X(1/\sqrt l)$。所得费用为
$$
      C_L\mathcal P(f)(1+|\log l|)\,
              l^{3/4}/g_X(1/\sqrt l)
        \le C_L\mathcal P(f)(1+|\log l|)
         (a^2l)^{3/4-\beta/2}\sqrt{a^{-2} N_X(a)} .
$$
两段按二幂相加，用高斯半群的一次收缩，即得 (1) 首项。$\chi b$ 换回 $b$ 在低时间支撑外同样只有指数尾。

对二次范数，源时间 $s\le t/2$ 用高斯从一次到二次的 $C/\sqrt t$ 上盖。$s\ge t/2$ 时从 $4/3$ 到二次的代价为 $C(t-s)^{-1/4}$，故依 (7)、(6) 在与交接档可比时的说明，费用至多
$$
  C_L\mathcal P(f)\,t^{1/4}(1+|\log t|)
       \left(\int_{t/2}^t(t-s)^{-1/2}ds\right)^{1/2}
                 (N_X(a)/t)^{1/2}.
$$
这就是 (1) 次项所需。以上只在固定动量盘上用 (2)，故不可据此在 $t\asymp1$ 保持同一费用。即使 $t\asymp a^{-1}$，(1) 检测的也是任一固定的光滑质量窗，不保证未试探的全部重数或高质量成分收敛。

[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md
[spin]: ../../../20261211-ising-c4-05/boost/spin.md
[tube]: ../../../20261211-ising-c4-05/energy/tube.md
[spectrum]: ../../../20261211-conformal-locality/light/scalar.md
[boost]: ../ground/boost.md
