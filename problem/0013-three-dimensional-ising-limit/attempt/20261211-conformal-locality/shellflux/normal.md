# 真实法向两侧的一阶涂抹与横向二阶项

本页沿用[点型 (1)–(5)](point.md)及[热磁波增益 (1)–(7)](gain.md)的单切线输入。$E=1+a+b$，$\mathcal D=\operatorname{Dom}(E^{1/2}(1+b)^{1/2})$，$\mathcal D^*$ 表其反对偶。$v$ 方向真空相位取 $e^{ibv}$，横向为 $e^{-iky}$。位移酉为 $V_g=e^{ibG_g}$。所有图上等式沿用同一个零轴。

## 定义与真空向量

取实 $f,h\in C_c^\infty(\mathbb R)$，$g$ 实光滑有界且各阶导数有界。对任意 $u\in\mathbb R$，置连续型
$$
  L_g(u)=\iint f(y)h(v)\big(
       V_g\phi(u,v,y)V_g^*-\phi(u,v+g(y),y)
                                  \big)\,dy\,dv .
$$
由点共轭，$L_g(0)=0$。对 $\sigma=\pm1$，取
$$
       p_\sigma(x)=\frac{-6}{(x+i\sigma)^4},\quad x>0,\qquad
       A^\sigma_\epsilon
           =\frac{1}{\sigma\epsilon}\int_0^\infty
                                 p_\sigma(x)L_g(\sigma\epsilon x)\,dx .
$$
因点型有一致的 $\mathcal D\to\mathcal D^*$ 上盖，积分按弱型成立。$\int x p_\sigma(x)dx=1$，可用下文的转线计算。

记 $\Xi$ 为 $\iint f(y)h(v)\phi(0,v,y)\Omega\,dy\,dv$，$\Xi_g$ 取第二项的移位版本，均在 $\mathcal D^*$ 中。则有**每个 $\epsilon>0$ 的精确等式**
$$
 \boxed{\begin{aligned}
           A^+_\epsilon\Omega&=A^-_\epsilon\Omega\\
               &=-\frac{6i}{\epsilon}\int_0^\infty
                  \frac{V_g e^{-\epsilon t a}\Xi
                                      -e^{-\epsilon t a}\Xi_g}
                       {(1+t)^4}\,dt .
 \end{aligned}}                                                      \tag{1}
$$
确实 $L_g(u)\Omega=V_g e^{iua}\Xi-e^{iua}\Xi_g$。对每个 $a_0\ge0$，
$$
           \int_0^\infty p_\sigma(x)e^{i\sigma\epsilon x a_0}\,dx
             =-6i\sigma\int_0^\infty
                          \frac{e^{-\epsilon t a_0}}{(1+t)^4}\,dt
$$
由 $x=i\sigma t$ 的轮廓，所在四分之一平面内指数模至多一，唯一极点在另一侧。对 $x p_\sigma(x)$ 同理得到一阶矩。谱演算在所用图上有界，故可分别对两项使用。式 (1) 不含 $A_\epsilon^\sigma$ 的伴随波相等这一断言。

## 二阶项

取 $\widehat h_+(b)=\int e^{ibv}h(v)\,dv$，横向用 $Y$ 表示，依照外测度 $db\,dk/b$ 的规范把 $\widehat f(k)$ 的位置系数写为 $f(Y)$，即恢复 $f$ 用 $dk/(2\pi)$。令
$$
 \begin{aligned}
       j_r&=J_X[e^{-rN^2}],\\
       B_r&=\left(\frac{\Lambda^2}{4r}-\frac12\right)j_r,\qquad
       \mathcal B_r=6\int_0^\infty \frac{t B_{tr}}{(1+t)^4}\,dt .
 \end{aligned}
$$
则在 $\mathcal D^*$，对 $0<\eta<(3-4\beta)/10$ 有
$$
 \boxed{\begin{aligned}
       A^\sigma_\epsilon\Omega(b,Y)
            &= e^{ibg(Y)}\widehat h_+(b)
              \left[
                 \left(-g'f'-\tfrac{ib}2(g')^2 f\right)(Y)J_X1
                          +g''(Y)f(Y)\mathcal B_{\epsilon/(2b)}
               \right]+O_{g,f,h,\eta}(\epsilon^\eta).
 \end{aligned}}                                                      \tag{2}
$$
特别若 $g$ 在 $\operatorname{supp}f$ 的邻域恒定，则 $A^\sigma_\epsilon\Omega=O(\epsilon^\eta)$。式中 $\Lambda$ 为内部长度，$N$ 为磁输入质量。单项 $J_X1$ 按图解释。它前面的 $f,g,h$ 系数的诸般乘法在下面的范数估计中一并处理。若有参考纯幂 $d$ 的长度变换，(2) 的 $\mathcal B_{\epsilon/(2b)}$ 在该参考下趋于 $(d-1)J_X1$，见末节。这里尚未给一般实际切线的这一识别。

## 正热时展开

写
$$
        R(u)=V_g e^{-u a}\Xi-e^{-u a}\Xi_g,\qquad
                       \tau=u/(2b),\qquad u>0 .
$$
在正 $b$ 上以横向位置表示，
$$
     \frac{R(u)}{\widehat h_+(b)}
        =\left(e^{ibG_g(Y)} (e^{\tau\partial_Y^2} f)(Y)
                         -(e^{\tau\partial_Y^2}(e^{ibg}f))(Y)\right)
                                                            j_\tau .
                                                                    \tag{3}
$$
左边只是省掉共同因子，在其零点也用右边定义。先将 $b$ 限于正紧带验证即可。声称
$$
 \begin{split}
   \frac{R(u)(b,Y)}{u}
       =e^{ibg(Y)}\widehat h_+(b)\left[
           \left(-i g'f'+\tfrac b2 (g')^2 f\right)(Y)J_X1
                                       +i g''(Y)f(Y) B_\tau\right]
                                          +\mathcal R_u(b,Y),\\
                    \|\mathcal R_u\|_{\mathcal D^*}\le C_\eta u^\eta
                                            \qquad (0<u\le1).
 \end{split}                                                         \tag{4}
$$
先设 $\tau\le1$。下文常数可乘 $b$ 的正幂多项式，均由 $\widehat h_+$ 支付。$O_1$ 表横坐标上的 $L^1(dY;\mathcal K_X)$ 范数上盖。令 $G_g(Y)=g(Y)+D(Y)$。由[热增益 (2)](gain.md)和 $|D(Y)|\le C_g\Lambda^2$，
$$
     e^{ibD(Y)}j_\tau
        =j_\tau+\tfrac12 ib g''(Y)\Lambda^2 j_\tau
               +O\left(b\tau^{1+\eta}+b^2\tau^{2-\delta_+/2}\right)
$$
于内部范数，对 $Y$ 一致。这里 $\|\Lambda^{2m}j_\tau\|\le C_m\tau^{m-\delta_+/2}$ 来自磁质量稿余弦长度二幂分解。因 $\|e^{\tau\partial_Y^2}f-f\|_1\le\tau\|f''\|_1$，在二阶项只留 $f(Y)$ 即够。余下两个热半群项取一次 Taylor，
$$
 \begin{aligned}
       e^{ibg}e^{\tau\partial_Y^2}f-e^{\tau\partial_Y^2}(e^{ibg}f)
         &=\tau e^{ibg}\left(-2ibg'f'-ibg'' f+b^2(g')^2 f\right)
                   + O_{L^1}\left(b(1+b)^m\tau^2\right).
 \end{aligned}
$$
误差中的 $b$ 可先在两个零阶系数上同时扣去 $b=0$，对 $0\le b\le1$ 由 $b$ 的一阶导数上盖，$b\ge1$ 时用各自四阶横向导数的多项式界。合并后除以 $2b\tau$，便得 (4) 首行先用 $j_\tau$ 替代 $J_X1$ 的形式，余项在省掉 $\widehat h_+$ 后为 $O_1((1+b)^m\tau^\eta)$。

在每个 $b$ 纤维上有
$$
        \|E^{-1/2}v\|_{L^2(dk;\mathcal K_X)}
                      \le C b^{1/4}\|v\|_{L^1(dY;\mathcal K_X)} .
                                                                    \tag{5}
$$
因为 $E\ge1+k^2/(2b)$，其逆关于 $k$ 的积分至多 $C\sqrt b$，再用 Fourier 变换上确界即可。所以以上余项积分 $db/b$ 后有 $O(u^\eta)$ 的 $\mathcal D^*$ 范数，关键为 $\eta<1/4$。

若 $\tau\ge1$，有 $\|\Lambda^{2m}j_\tau\|\le C_m\tau^{m-\delta_-/2}$，同样按余弦长度二幂分段。对 (3) 中两项在两个指数位置均扣去恒等，$O_1$ 余量为 $C_g b\tau^{-\delta_-/2}\|f\|_1$。除以 $u$ 后及 (4) 右边仍用 $j_\tau$ 的各项在 $0<b\le u/2$ 上均为 $O_1(1)$。故 (5) 给总图误差 $O(u^{1/4})$。

最后，将 (4) 中第一项所用的 $j_\tau$ 改成 $J_X1$。在固定 $b$ 的图中用 $E^{-1}\le 2b/N^2$ 及磁质量上盖，
$$
   \int \frac{2b}{N^2}(1-e^{-\tau N^2})^2d\rho_X(N)
                  \le C b(\tau^{1-\delta_-}+\tau^{1-\delta_+}) .
$$
可在 $N=\tau^{-1/2}$ 的两侧按二幂段计算。横向测试有一致二次上盖乘 $1+b$，所以乘 $\widehat h_+$ 后积分，图误差至多 $C u^{(1-\delta_+)/2}$。这里用 $\delta_->0$ 支付 $b\downarrow0$。这证明 (4)。

对 $u\ge1$，$\|R(u)/u\|_{\mathcal D^*}\le C/u$ 由 (3) 前的图定义及保图性即得。$B_\tau$ 的内部范数至多 $C(\tau^{-\delta_+/2}+\tau^{-\delta_-/2})$，故带上横向紧窗和 $\widehat h_+$ 后由 (5) 得到 $u\ge1$ 时一致有界的图范数。于是 (4) 的余项上盖可按 $C u^\eta$ 延至整条正半轴。代入 (1)，以 $6t/(1+t)^4$ 作权且该权积分为一，即得 (2)。

## 有侧算符配对

取 $D>\sup\operatorname{supp} h+2\|g\|_\infty+1$，$C$ 为 $W_D=\{u<0,v>D\}$ 的有界平移光滑算子。则
$$
              \langle C\Omega,A^+_\epsilon \xi\rangle
                          =\langle\Omega,A^+_\epsilon C^*\xi\rangle
                 \qquad(\xi\in\mathcal D).                         \tag{6}
$$
对 $A^-_\epsilon$ 取 $D'<\inf\operatorname{supp} h-2\|g\|_\infty-1$ 和 $\{u>0,v<D'\}$ 中的相同算子，结论相同。事实上对任一 $x>0$，$C$ 或 $V_g^* C V_g$ 均在所需的对楔内，用[点共轭稿 (5)](point.md)的场型与算子域一致性即可把它移过相应的磁点。法向 $u$ 的整个半轴都可用。

注意 (6) 右端用的是**伴随**真空腿。若要直接用 (1) 的那枚真空腿，可用
$$
          \langle \xi,A^+_\epsilon C\Omega\rangle
                           =\langle C^*\xi,A^+_\epsilon\Omega\rangle
                                                                    \tag{7}
$$
及负侧版本。若 $g$ 在 $\operatorname{supp} f$ 附近恒定，则 (7) 的右侧为 $O(\epsilon^\eta)$。对 (6) 的右侧，伴随真空腿在转线时会遇到极点，[伴随稿 (1)–(5)](adjoint.md)保留极点后证明了这一情形下的同阶上盖。

## 参考核与范围

在参考纯幂表示中，按 [02 的标量波 (3)](../../20261211-ising-c4-02-entropy/scalar.md)，
$$
            B_r=J_X[(d-1-rN^2)e^{-rN^2}] .
$$
在 (2) 的系数下，该波趋于 $(d-1)J_X1$。具体 $rN^2 e^{-rN^2}$ 也可用 $C(1-e^{-rN^2})$ 上盖，用 (4) 末尾估计再按 $t$ 积分即可。对一般实际切线，$B_r$ 仍有内部范数 $O(r^{-\delta_+/2})$，并未由此获得图弱极限。式 (1) 是两枚有侧**复测试**的真空向量相等，不能用它代替有界算子的局域交，也不能由它把 (7) 的晚楔换到另一侧。
