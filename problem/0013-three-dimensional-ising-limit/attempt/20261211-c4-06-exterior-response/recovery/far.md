# 磁预解波的远横位置尾与应力二点

Lacia，ising-06，2026-12-11，第一版。使用本目录[平面剪切 (1)–(3)](shear.md)、07 的[全角动量 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/angle.md#球内欧氏读数)和 t13t 的[分离应力剪切](../../20261211-conformal-locality/midpoint/shear.md)。精确首项另用 t13t 的[短距端自旋二 (1)](../../20261211-conformal-locality/escape/length/shear.md)。以下为这些上游条件下的推导。预解波可直接选择法向涂抹的有理质量权，本页没有反演到任意点值热参数。

## 结论

在单位轴距二点为一的一枚实际切线 $X$ 上，沿用单磁质量嵌入 $J$、位置概率 $\mu$、真实长度 $\Lambda^2=\mu(x^2)$。置
$$
          U_p=J[(p^2+M^2)^{-1}],\qquad
          n_p=p^{-1}K_X(1/p),\qquad p>0 .
$$
存在一致的 $5/2<\gamma<3$，对任意 $I\Subset(0,\infty)$ 和 $E\Subset\mathbb R^\times$ 有
$$
 \boxed{\quad
     \int_I\langle U_{ps},\mu(\mathbf1_E)U_{ps}\rangle ds
                       \le C_{I,E} p^{-4-\gamma}n_p,\qquad p\ge1 .
     \quad}                                                        \tag{1}
$$
对每个整数 $k\ge1$，令 $V_{p,k}=J[(1+M^2/p^2)^{-k}]$。对任意 $\gamma'<\gamma$ 有
$$
 \boxed{\begin{aligned}
    \langle V_{p,k},\mu(\mathbf1_{\{|x|>R\}})V_{p,k}\rangle
         &\le C_{k,\gamma'}n_p(1+pR)^{-\gamma'},\\
    \langle V_{p,k},\mathcal T_X V_{p,k}\rangle+
                 p^2\|\mathcal T_X V_{p,k}\|^2
         &\le C_{k,\gamma'}n_p p^{-\gamma'}\qquad(p\ge1),\\
    \mathcal T_X&=\mu\big(x^2\min(1,|x|)\big).
 \end{aligned}}                                                     \tag{2}
$$
第一行适用于任意 $R\ge0,\ p>0$。

若 $X$ 的短距端趋于有尺度律的 $Q$，即 $\sigma_{\log r}X\to Q$ 于 $r\downarrow0$，则 (1) 可对这枚固定 $X$ 取 $\gamma=3$，(2) 中取任意 $\gamma'<3$ 时各常数的尺度范围见末节。更精确地，设 $\Delta\in(1/2,3/4)$ 为 $Q$ 的磁维数，$\delta=\Delta-1/2$，$c_*=-3\Delta/(4\pi C_{T,Q})$ 采用[短距端稿](../../20261211-conformal-locality/escape/length/shear.md)的归一。令
$$
     k_{2,X}(h)=\int_{\mathbb R^2}
        \langle T_D(h,\mathbf y)T_D(0)\rangle\,d^2\mathbf y ,
$$
其中 $D$ 为面内对称无迹单位张量。则在 $s>0,\ x\ne0$ 上，正测度有以下局部弱极限，
$$
 \boxed{\quad
    \frac{p^8}{K_X(1/p)}
       \langle U_{ps},\mu(dx)U_{ps}\rangle\,ds
       \ \longrightarrow\
   \frac{-c_*\,2^{-2\delta}\Gamma(7/2-\delta)}
               {\sqrt\pi\,\Gamma(\delta)}
           s^{-8+2\Delta} k_{2,X}(x)\,ds\,dx .
        \quad}                                                      \tag{3}
$$
这是对固定开横区和预解参数同时作测试的极限。系数用短距极限 $Q$ 的磁应力常数，横向函数却是原切线 $X$ 的真实剪切二点。未要求趋于 $Q$ 的速率。

## 平面积分剪切的小距离估计

$S_X(h;r)$ 的符号按[平面剪切稿](shear.md#陈述)，磁点轴为 $e_y$，插入张量为 $T_{xx}-T_{yy}$。对 $h$ 在任一避开零的紧集，$0<r\le1$ 有
$$
               |S_X(h;r)|\le C r^\gamma K_X(r).                    \tag{4}
$$
核对时，将原磁点轴换成 $e_x$ 后积分反号，所以可用两轴归一磁乘积之差的一半。两磁点各取半径 $r/16$ 的小壳代表，乘积除 $K_X(r)$ 后范数一致有界，实际取外侧条件代表即可，见[短距端稿的代表](../../20261211-conformal-locality/escape/length/shear.md#结论)。选绕轴的等变代表，或对保持无向轴的旋转群作平均，保持全部分离读数。因两轴差和无向轴对称，旋转自旋零、一均消失。

对距轴中点 $d$ 的一枚应力，$d\gg r$，用垂直于连接方向的中垂面作 OS 配对。应力一侧的二次范数为 $O(d^{-3})$。在磁端用 07 [全角动量 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/angle.md#球内欧氏读数)，取 $a=r,\ L=d/2,\ L_0=4r$。二阶用固定自旋的 $5/2+\eta_2$，三阶及以上用 $C C_1^j(8r/d)^{j+1/2}$ 再求和。故可取 $5/2<\gamma<\min(3,5/2+\eta_2)$，得到 $C d^{-3}(r/d)^\gamma K_X(r)$ 的绝对上盖。在平面上积分即得 (4)。紧段内其余 $r$ 用[平面剪切 (1)](shear.md#陈述)补足。

若短距端如 (3) 的假设，取 $a=(e_y+e_x)/\sqrt2,\ b=(e_y-e_x)/\sqrt2$ 两正交方向。$T_{ab}=(T_{yy}-T_{xx})/2$。短距端自旋二式在这两个轴给归一磁差的主项 $c_* r^3 T_{ab}(0)$。在固定远区，可先在远区之内选一固定半径 $R$ 作条件投影。其误差 $o(r^3)$，配应力时可在从选定 $h$ 紧集到无穷远的整片用 $C d^{-3}$ 乘此误差上盖，平面积分可和。由 $\int\langle T_{ab}(h,\mathbf y)T_{ab}(0)\rangle d^2\mathbf y=k_{2,X}(h)/2$，得
$$
        \frac{S_X(h;r)}{r^3 K_X(r)}
                   \longrightarrow -\frac{c_*}{2}k_{2,X}(h) .       \tag{5}
$$
该收敛在所述 $h$ 紧集上一致。因而可在 (4) 改取 $\gamma=3$，此时常数允许依赖 $X$。

## 六维变换

取 $g\ge0$ 光滑紧支于 $\mathbb R^\times$，设
$$
 \begin{aligned}
      D_g(p)&=\int g(h)\|G_p(h)\|^2dh,\\
      F_g(p)&=\langle U_p,\mu(g)U_p\rangle,\qquad
      B_g(p)=\frac2\pi\int_{\mathbb R} F_g(\sqrt{p^2+k^2})\,dk .
 \end{aligned}
$$
$G_p$ 用[平面剪切 (2)](shear.md#陈述)的向量。由该式的 Fourier 正性及 (4)，对于任意正紧区间 $I$，
$$
       \int_I D_g(ps)\,ds\le C_{g,I}p^{-4-\gamma}K_X(1/p)
                                                 \qquad(p\ge1).      \tag{6}
$$
确实以一枚在 $I$ 上不小于一的非负光滑环窗测试六维变换，频率缩放为 $p$。换到实变量后 $p^{-6}S_X(h;|\mathbf r|/p)/(|\mathbf r|/p)^2$ 乘以 Schwartz 核。由 (4) 在原点附近上盖为
$$
          C p^{-4-\gamma}K_X(1/p)
                    |\mathbf r|^{\gamma-2-2\beta}
                                  \qquad (|\mathbf r|\le1).
$$
在 $1\le|\mathbf r|\le p$ 只需固定多项式上盖，在 $|\mathbf r|\ge p$ 用平面剪切稿 (1) 和快降。六维环带上 $s^5 ds$ 与 $ds$ 可比。

在短距端假设下再用 (5) 和 $K_X(t/p)/K_X(1/p)\to t^{-2\Delta}$，同一支配收敛给出
$$
  \frac{p^7}{K_X(1/p)}D_g(ps)\,ds
       \longrightarrow
          a_\delta\,s^{-7+2\Delta}\,ds\int g k_{2,X},\qquad
  a_\delta=\frac{-c_*\,2^{1-2\delta}\Gamma(3-\delta)}
                                    {\pi\Gamma(\delta)}              \tag{7}
$$
于正轴局部弱意义。这里用
$$
    \mathcal F_{\mathbb R^6}|\mathbf r|^{-2\delta}
       =2^{6-2\delta}\pi^3
                 \frac{\Gamma(3-\delta)}{\Gamma(\delta)}
                               |\mathbf p|^{2\delta-6}.
$$
可将幂写成 $\int_0^\infty t^{\delta-1}e^{-t|\mathbf r|^2}dt/\Gamma(\delta)$ 后直接作 Gaussian 变换，分离原点的测试下各步收敛。除以平面剪切 (2) 中的 $16\pi^4$ 就得到 (7)。

## 消去一维平移

置 $E_p=(M^2+p^2)^{1/2}$，$w_{p,t}=J[E_p^{-1}e^{-|t|E_p}]$。在位置概率的膨胀空间上，$G_p$ 是 $t\mapsto Vw_{p,t}$ 按位置谱 $x$ 作 $t\mapsto t+x$ 平移后的向量。确实 Fourier 变换为 $2e^{-ikx} VU_{\sqrt{p^2+k^2}}$。因此
$$
 \begin{aligned}
     D_g(p)&=\int\langle w_{p,t},\mu(g(x+t))w_{p,t}\rangle\,dt,\\
     B_g(p)&=\int\langle w_{p,t},\mu(g(x))w_{p,t}\rangle\,dt .
 \end{aligned}                                                      \tag{8}
$$
第二式用 Plancherel，系数为 $4/(2\pi)$。这一步是 $L^2(dt)$ 上按谱作平移，不要求对位置变量的尖点取向量值。

取 $g_1$ 非负、光滑紧支于 $\mathbb R^\times$，在 $g$ 支撑的一固定邻域为一。对小的固定 $a>0$，$|t|\le a$ 时 $|g(x+t)-g(x)|\le C_g a g_1(x+t)$，且 $g(x)\le C_g g_1(x+t)$。在 $|t|>a$ 时由 $E_p\ge p$ 和磁质量上盖，$\int\|w_{p,t}\|^2dt$ 的这部分至多 $C e^{-ap}$，$p\ge1$。故
$$
    B_g(p)\le C_g D_{g_1}(p)+C_g e^{-ap},\qquad
    |D_g(p)-B_g(p)|\le C_g a D_{g_1}(p)+C_g e^{-ap}.
$$
(6) 对 $B_g$ 成立。先令 $p\to\infty$ 再令 $a\downarrow0$，(7) 也对 $B_g$ 成立。

## Abel 反演

由 $B_g(ps)=\frac{2p}{\pi}\int_{\mathbb R}F_g(p\sqrt{s^2+u^2})du$ 和正性，对 $0<a<b$ 有
$$
      \int_a^b F_g(pt)\,dt\le C_{a,b}\,p^{-1}
                                     \int_{a/4}^{a/2} B_g(ps)\,ds .
$$
把 $g$ 取成在 $E$ 上不小于一，给 (1)。

为取精确首项，写 $K_p=K_X(1/p)$，
$$
           b_p(z)=\frac{p^7}{K_p}B_g(p\sqrt z),\qquad
           f_p(t)=\frac{p^8}{K_p}F_g(p\sqrt t).
$$
直接换元给
$$
             b_p(z)=\frac2\pi\int_z^\infty
                              \frac{f_p(t)}{\sqrt{t-z}}\,dt .
$$
对 $\psi\in C_c^\infty(0,\infty)$，设
$$
    A_\psi(z)=\int_0^z\frac{\psi'(y)}{\sqrt{z-y}}\,dy .
$$
则
$$
                \int\psi(t)f_p(t)dt
                     =\frac12\int A_\psi(z)b_p(z)dz .                \tag{9}
$$
由 $\int_y^t[(t-z)(z-y)]^{-1/2}dz=\pi$ 即得。为说明在此无穷端一致可积，对 $T\ge1$ 在 (6) 用 $p\sqrt T$ 和 $\gamma=3$，得
$$
              \int_T^{2T} b_p(z)dz
                    \le C_g T^{-5/2+\beta}.
$$
$A_\psi$ 在零附近消失，改用 $|\psi'|$ 后仍在大端有 $O_\psi(z^{-1/2})$ 上盖。所以换序、去尾和使用 (7) 均合法。

由 (9) 可将极限 $b_p$ 唯一反演。对候选幂 $s^{-8+2\Delta}$，直接代入 $B_g$ 的定义，所多因子为
$$
      \frac2\pi\int_{\mathbb R}(1+u^2)^{-4+\Delta}du
          =\frac2{\sqrt\pi}
                         \frac{\Gamma(3-\delta)}{\Gamma(7/2-\delta)} .
$$
将 (7) 的 $a_\delta$ 除以这一因子即得 (3)。从 $t=s^2$ 换回 $s$ 时，对应测试和 Jacobian 同时换元。$g$ 用线性分解去掉符号限制。正测度局部有界及乘积测试的稠密性把极限推到任意连续紧支联合测试。

## 从参数平均到有理波

对固定 $E$ 写
$$
           u(s)=\mu(\mathbf1_E)^{1/2}\,p^2 U_{ps}/\sqrt{n_p}.
$$
在 $1/2\le s\le2$ 上，任意固定阶导数的范数一致有界。事实上 $M\le p$ 时 $\rho_X([0,p])\le Cn_p$，在 $M\asymp2^j p$ 的带上用 $C 2^{2j\delta_+} n_p$，质量函数和相对参数导数至少按 $2^{-2j}$ 降。另一方面 $\int_{1/2}^2\|u(s)\|^2ds\le C p^{-\gamma}$。欲估计 $u^{(l)}(1)$，对任意固定整数 $m>l$，取光滑紧支测试使其在次数低于 $m$ 的多项式上读取第 $l$ 阶导数。缩放到 $1$ 附近半宽 $a$，Taylor 余项及测试的二次范数给
$$
         \|u^{(l)}(1)\|\le C_{m,l}
                  (a^{-l-1/2}p^{-\gamma/2}+a^{m-l}).
$$
取 $a=c p^{-\gamma/(2m+1)}$ 再将 $m$ 选得足够大，范数平方有任意 $\gamma'<\gamma$ 的幂。用 $s^2$ 替代 $s$ 作微分可直接得到每个整数次的 $V_{p,k}$。

先用不依赖切线的 $\gamma<3$。把位置区间 $1\le|x|\le2$ 的估计按 $X\mapsto\sigma_{\log R}X,\ p\mapsto pR$ 换回，得到
$$
      \langle V_{p,k},\mu(\mathbf1_{R\le|x|\le2R})V_{p,k}\rangle
                \le C n_p\min(1,(pR)^{-\gamma'}).
$$
当 $pR\le1$ 只用 $\|V_{p,k}\|^2\le Cn_p$。取 $2<\gamma'<\gamma$ 向外求和给 (2) 第一行。在 $|x|\le1$ 对三次权求和，在外部对二次权求和，得到 $\langle V_{p,k},\mathcal T_X V_{p,k}\rangle\le C n_p p^{-\gamma'}$。

为取算子本身的范数，用 $\mathcal T_X^2\le\Lambda^2\mathcal T_X$。对每个固定整数 $j\ge0$ 还有
$$
                  \|\Lambda^j V_{p,k}\|\le C_{j,k}p^{-j}\sqrt{n_p}.
                                                                    \tag{10}
$$
确实把 $(1+M^2/p^2)^{-k}$ 写成 $e^{-t M^2/p^2}$ 对 $t^{k-1}e^{-t}dt/\Gamma(k)$ 的平均。对 Gaussian 的参考余弦原像，在长度 $\sqrt t/p$ 及外部作光滑二倍分片。由[单磁余弦支撑 (2)](../../20261211-conformal-locality/light/scalar.md#长度支撑)，第 $l$ 个分片可多乘 $(C 2^l\sqrt t/p)^j$。该片变回质量端后的绝对值为
$O_N(e^{-c4^l}(1+M\sqrt t/p)^{-N})$，由 Gaussian 原像分部积分得到，首片含零点，用偶延拓。以真实质量上盖求平方积分则范数至多 $C e^{-c4^l}\sqrt{n_{p/\sqrt t}}$。由滑动幂，$n_{p/\sqrt t}\le C n_p(t^{-\delta_-}+t^{-\delta_+})$，故分片和 $t$ 积分均收敛。此即 (10)。

在 $\Lambda\le p^{-1+\epsilon}$ 用 $\mathcal T_X^2\le\Lambda^2\mathcal T_X$，其外以 $\mathcal T_X^2\le\Lambda^4$ 和 (10) 任意高阶给任意逆幂。先把目标 $\gamma'$ 略增，再取 $\epsilon$ 足够小，即得 (2) 第二行，较小的 $\gamma'$ 当然也可用。

## 短距固定分支的常数

对满足 (5) 的单条 $X$，上述 $s$ 插值已对每个固定正距横窗给所有 $\gamma'<3$。为把 (2) 扩展到无穷横轴，须区分短距与长距。下文给出精确范围。

在 $0<R\le1$ 时，上述环窗估计对 $\sigma_{\log R} X$ 具有同一常数（允许依赖 $X$）。确实[短距端自旋二 (1)](../../20261211-conformal-locality/escape/length/shear.md#结论)可用到同一固定物理半径 $r_0$。换单位到 $R$ 后可用到 $r_0/R\ge r_0$，误差上盖取 $\sup_{0<t\le r_0}|\varepsilon(t)|$ 即够，不用收敛速度。因而对 $\mu(x^2\min(1,|x|)\mathbf1_{|x|\le1})$，(2) 第二行可以取任意 $\gamma'<3$。

对 $R\ge1$ 的环窗，直接在 (4) 以前的证明中固定一枚物理内端半径 $r_0'$ 足够小。$r\le r_0'/2$ 时，短距投影在 $r_0'$ 上的范数至多 $C_X r^3 K_X(r)$。只保留内端平面角频率二的投影，因平面积分中的剪切只读该角频率。它在所有三维旋转分量中只含自旋至少二。在距原点 $d\gg r_0'$ 的壳上，从 $r_0'$ 起使用 (4) 的严格指数 $\gamma_0\in(5/2,3)$，得到
$$
       |S_X(h;r)|\le C_X r^3 K_X(r)|h|^{-1-\gamma_0},
                \qquad |h|\ge1,\quad r\le r_0'/2 .
$$
内端条件代表可放在 $2r_0'$ 球内，由上游的薄壳分隔。对其余 $r$，使用无短距假设的统一远区界 $C K_X(r) r^{\gamma_0}|h|^{-1-\gamma_0}$ 当 $|h|\gg r$，以及平面剪切稿 (1) 的 $C K_X(r)/r$ 当 $|h|\lesssim r$。后一个更精确的二点版本直接在[平面剪切 (8)](shear.md#反演与零高度)取 $b=t/r^2$ 并用滑动幂得到。综上全体 $r>0,\ |h|\ge1$ 都可用 $C_X K_X(r) r^3 |h|^{-1-\gamma_0}$。因此在 (6) 可同时取 $\gamma=3$ 和积分权 $g(h)=h^2\mathbf1_{|h|\ge1}$，因为 $\gamma_0>2$。可先取该权的非负连续紧支逼近，实空间的上述上盖可在 $h$ 积分，六维频率侧用正性和单调收敛。将这一上盖移给 (8) 的 $B_g$ 时，用 $g(x)\le C(1+|x+t|^2)\mathbf1_{|x+t|\ge1/2}$ 于 $|t|\le1/2$。大 $t$ 尾只需 $w_{p,t}$ 的一次长度矩指数上盖。利用
$$
      w_{p,t}=\pi^{-1/2}\int_0^\infty
              u^{-1/2} e^{-p^2u-t^2/(4u)}Jg_u\,du
$$
和 (10) 证明中的 Gaussian 估计即可，留出 $e^{-p|t|/2}$ 后仍有可积支配。对 $\mu(g)^{1/2}p^2U_{ps}/\sqrt{n_p}$ 作插值，其相对参数导数的一致上盖由 (10) 的 $j=1$ 给出。故 (2) 第二行在该分支对全部 $\gamma'<3$ 成立。

(2) 第一行若要求**所有** $R\ge1$ 同时成立，以上只给
$$
    \langle V_{p,k},\mu(\mathbf1_{|x|\ge R})V_{p,k}\rangle
        \le C_X n_p p^{-\gamma'}R^{-2}
                        \qquad(p\ge1,\ 2<\gamma'<3)
$$
及原有的一致 $\gamma_0$ 上盖。未证明任意 $\gamma'<3$ 在整个长距端都给 $(pR)^{-\gamma'}$。

## 版本和限制

本目录平面剪切稿取 `f2c7d220`，07 全角动量稿取 `55a268a6`，t13t 短距端稿取 `a14442a3`，平面积分剪切稿取 `bb97a01b`。均按相应文件最后提交。首项 (3) 并未直接给出 $s$ 的逐点极限。上述估计仍未决定法向差商中的二阶内部长度系数。
