# 在单位磁荷原子处，第二枚根也要完全移动

`ising-c4-01` · Lacia。候选。接[单侧集中稿 (1)–(2)](contact.md)，用[磁荷半径公式](charge.md)、[分区法向 (1)](../rank/local.md)的实分式、[实移相位][phase]及[短距代换 (4)][transfer]。以下 $\mu$ 是单侧集中稿得到的固定测度 $\sigma$。它可能没有方差。只在其光滑近似上读第二根。

## 结论

写 $U=Z,W$，两场有全排名最优比一的短距比较，反向常数 $D>1$。设
$$
       F_Z(\mu)=F_W(\mu)=1,\qquad
      \sup_x F_Z(\mu|_{B_R(x)})\le1-\delta
                               \qquad(R,\delta>0).
$$
$J_U(t\mu)$ 的留数按
$$
     p_U=\lim_{t\uparrow1}(1-t)J_U(t\mu),\qquad
                               0<p_Z\le p_W
$$
理解，由[单侧集中稿](contact.md#单位谱点)给出。

任选 $s_i\downarrow0$。用同一枚非负近似恒等作 $\mu_i=\mu*\varphi_{\epsilon_i}$，每个 $\epsilon_i$ 充分小，使得两场同时对任一固定 $c>0$ 有
$$
       c s_i J_U((1-c s_i)\mu_i)\longrightarrow p_U .               \tag{1}
$$
可以先按正有理 $c$ 对角选取，再按单调性扩到任意 $c$，也适用于 $c_i\to c>0$。允许继续缩小这些磨光尺度。现在取任意 $0\le a_i\le\mu_i$，$|a_i|\to0$，如去掉一批势尾大的原点后相应的磨光余量。置
$$
                  f_i=\mu_i+s_i(\mu_i-a_i).
$$
则
$$
  \boxed{\begin{aligned}
        \lambda_{1,Z}(f_i)&=1+s_i+o(s_i),\\
        \lambda_{1,W}(f_i)&=1+s_i+o(s_i),\\
        \lambda_{2,W}(f_i)&=1+s_i+o(s_i).
  \end{aligned}}                                                    \tag{2}
$$
相反 $\limsup_i\lambda_{2,Z}(f_i)<1$。$a_i$ 可取光滑以直接使用各稿，非光滑有界密度先在 $\mu_i$ 的支撑内近似其比例，再用连续性，容许逐项选取任意精度。

## 磁荷对小质量的极点估计

先固定 $U$，只用其 $F_U(\mu)=1$。对任意 $0<d<1$ 用实分式
$$
          z_d(z)=\frac{z}{d+(1-d)z},\qquad
          L_i(z)=J_U(z(\mu_i-a_i)+z_d(z)a_i).
$$
由[实移相位 (4)][phase]，$L_i$ 是上半平面 Pick 函数。它在 $0\le z<1$ 实全纯，因为 $0\le z\le z_d(z)<1$，且 $F_U(\mu_i)\le1$。在共同的小圆盘也全纯，$L_i(0)=0$，$L_i'(0)=|\mu|+(d^{-1}-1)|a_i|$。在该小圆盘有
$$
                         L_i(z)\to J_U(z\mu).
$$
确实 $\mu_i$ 有[整窗三点细层和的一致控制](charge.md#磨光和半径)，$a_i$ 弱收敛到零。用[磁荷稿 (2) 后](charge.md#磁荷的弱连续性)的有限组极化传递每个固定阶系数，统一小盘上盖用正系数及 $F_U(\mu_i)\le1$。这比仅知道 $|a_i|\to0$ 更强，后者单独没有给出高阶系数控制。

Herglotz 表示可写成
$$
                 L_i(z)=\int\frac{z}{1-\xi z}\,d\pi_i(\xi).
$$
这是把实极点参数取倒数，原子权除以极点平方，线性项在零加质量，非离散部分同样变换。共同无极点小圆和正段 $[0,1)$ 使正测度支在一份共同的 $[-C_d,1]$，总质量为 $L_i'(0)$。由固定阶系数收敛，$\pi_i$ 弱收敛到 $J_U(z\mu)$ 的相同表示，端点一质量为 $p_U$。因此对任意 $t_i\uparrow1$，
$$
                   \limsup_i(1-t_i)L_i(t_i)\le p_U .
$$
事实上积分核乘 $1-t_i$ 后至多一，离开一的任意邻域一致趋零。特别地当 $1-t_i\sim c s_i$ 且 $c>0$，由 (1) 下盖并取等。此时
$$
              \boxed{\quad (1-t_i)^2 D J_U(t_i\mu_i)[a_i]\to0 .\quad} \tag{3}
$$
因为 $L_i(t_i)-J_U(t_i\mu_i)$ 至少为
$(z_d(t_i)-t_i)D J_U(t_i\mu_i)[a_i]$，用正方向 Taylor 系数和 $z_d(t_i)-t_i\sim(1-d)(1-t_i)$。这个结论对两场都成立，即使一侧其它根可以逼近单位处。

## 把整个极点窗口放大

令 $t_i(u)=1/(1+s_i u)$。对每个固定 $u>1$，用 (3) 在 $(1+s_i)t_i(u)$ 处及正方向凸性，有
$$
  0\le J_U((1+s_i)t_i(u)\mu_i)-J_U(t_i(u) f_i)
       \le s_i t_i(u) D J_U((1+s_i)t_i(u)\mu_i)[a_i] .
$$
因此
$$
                 s_i J_U(t_i(u)f_i)\longrightarrow\frac{p_U}{u-1}.
                                                                    \tag{4}
$$
用[磁荷分式][odd]记
$$
     J_U(t f_i)=\int\frac{t}{1-\lambda^2t^2}\,d\eta_i(\lambda),
       \qquad \operatorname{supp}\eta_i\subset[0,1+s_i].
$$
其总质量为 $|f_i|$。把测度按 $v=(\lambda-1)/s_i$ 推前到 $[-\infty,1]$，取任一弱极限 $\eta$。在 (4) 中每个积分核恰为
$$
                   \frac{1+s_i u}{1+s_i u+\lambda}
                                      \frac1{u-v}.
$$
对固定 $u>1$，首因子在有限 $v$ 上局部一致趋于 $1/2$，远负端由后因子控制。故
$$
                    \frac12\int\frac{d\eta(v)}{u-v}
                                              =\frac{p_U}{u-1}.
$$
这说明 $\eta$ 在有限位置上的部分就是 $2p_U\delta_1$。直接乘 $u-1$ 再令 $u\downarrow1$，得端点质量正好 $2p_U$，剩下的非负测度只能在负无穷。这同时给两条第一倒根的 (2)，因为它们至多为 $1+s_i$，又必须承载单位点附近的正质量。

## 排除第二根移动不足

$Z$ 侧在 $\mu_i$ 的第一根之后有统一间距，由[单层排除](boundary.md#强源保留在本盒内)的单场估计。$f_i\le(1+s_i)\mu_i$，故其第二枚倒根仍有共同间距。若 $W$ 侧 (2) 的第三式不成立，抽子列有 $\lambda_{2,W}(f_i)\le1+(1-\eta_0)s_i$，其中 $0<\eta_0<1$。固定 $1-\eta_0<u<1$，在 $t_i(u)$ 处两场计数均为一。前述 $v$ 变量的两份测度在 $u$ 的固定小邻域都没有支撑，因而 (4) 仍按同一核传递，给出两枚严格负的极限。由[短距代换 (4)][transfer]，应有 $p_Z\ge D p_W$，矛盾。得证。

所以取 $h_l=\mu|_{E_l}$ 为[磁荷稿末节](charge.md#磨光和半径)的势尾良好限制，沿任何 $l_i\to\infty$，$\mu_i+s_i(h_{l_i}*\varphi_{\epsilon_i})$ 都要满足 (2)。每个固定 $l$ 的局部首根一致趋零，但这里还需 $l_i\to\infty$。不能直接使用依赖该局部模的统一间距去否定 (2)。

[phase]: ../../20261211-scale-rigidity/zero/phase.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[transfer]: ../rank/transfer.md
