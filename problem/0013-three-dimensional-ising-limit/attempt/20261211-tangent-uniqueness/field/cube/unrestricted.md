# 局部三标的下盖无需环带要求

采用[局部三标](local.md)、[双命中 (1)–(2)](dual-hit.md)、[镜对角控制 (1)](diagonal.md)、[重叠投影 (5)](remote.md)及各自的候选输入。下文直接去掉[局部三标 (1)](local.md#原格)的外场限制，包括原格逐尺度的说法。

## 结论

沿用[局部三标](local.md)原格记号。固定几何常数 $c_1,C_1$，$r\to\infty$，两标 $e,v$ 到镜面高度均为 $o(r)$，距 $x\in P$ 至多 $C_1r$，彼此相距至少 $c_1r$。$A=T_eT_v$，$a=E_f A$。镜面非负场 $f$ 只求有限支撑，强度、支撑及两标均可随 $r$ 改变。写 $Q_r=L(f\mathbf1_{B(x,r)})$、$z_*=x+\lfloor r\rfloor n$。充分大时有
$$
       \boxed{\qquad
        -\ell_f(A)\ge c\,a\,s_f(z_*) Q_r .
        \qquad}                                                     \tag{1}
$$
常数只依赖模型输入和几何。允许硬钉极限。相应地在任意实际磁切线、任意正单位和非负有界紧支面密度 $f$ 上，沿用[局部三标 (6)](local.md#实际切线)的连续记号及两标位置，
$$
       \boxed{\qquad
             J_f(y,w)\ge c\,s_f(x+rn)
                     q(f\mathbf1_{B(x,r)}) K_f^\perp(y,w).
        \qquad}                                                     \tag{2}
$$
取两标几乎处处的版本，中心和半径任意。极限次序及可数稠密化按该稿即可。以下全证原格式。

## 留一整个见证盒

取[局部三标 (3)–(4)](local.md#就近取见证)中的见证 $z$。记 $Q_u^{\rm mir}=\sigma_u\sigma_{\theta u}$，$c_u=\ell_f(Q_u^{\rm mir})$，有
$$
       -\operatorname{Cov}_f(A,Q_z^{\rm mir})\ge c a q_r,
         \qquad c_z\ge c s_f(z_*) q_r Q_r .
$$
前者来自[半壳配对 (2)–(3)](witness.md#半壳上配对的必要性)，后者来自[两路分开 (1)](passage.md#结论)和清洁 Harnack。两步都没有使用环带上盖。选择小固定 $\kappa>0$，$R=\lfloor\kappa r\rfloor$。对 $W=B_R(z)$ 内所有站有
$$
         b_u=-\operatorname{Cov}_f(A,Q_u^{\rm mir})
                                    \ge c' a q_r .                 \tag{3}
$$
这里及以下完整格盒用最大范数，$W$ 连同其镜像均与镜面、两端和两端反射保持固定倍 $r$ 的正距。

证明 (3)。先在两端各留小固定倍 $r$ 的开半盒，用[双命中替身](witness.md#把两端读数放到一张有限薄筒上)，把 $A$ 乘上两枚端簇都接通各自侧顶的指示，所得 $A'$ 有
$$
            E_f|A'|\le C a,\qquad
            E_f[A' F]= E_f[A F]
$$
对任何只读两端盒及其反射之外的插入 $F$ 成立。这里用[半壳稿 (5)](screen.md#两端的原振幅)的零报告版本。未出盒的反号簇翻号消去，不需要限制镜面支撑。再在 $z,\theta z$ 固定两枚完整无场盒，半宽为先于 $\kappa$ 选定的小固定倍 $r$，远离两端盒。给出两壁，$Q_u^{\rm mir}-Q_z^{\rm mir}$ 的预测上盖为
$$
                 C(\kappa+r^{-\gamma_1})q_r .
$$
确实两侧独立预测，各单点预测上盖为 $C g_r$，每处差预测按[镜对角稿 (3) 的证明](diagonal.md#同侧转到异侧)至多 $C(\kappa+r^{-\gamma_1})g_r$。故 $|b_u-b_z|\le C a(\kappa+r^{-\gamma_1})q_r$。固定 $\kappa$ 足够小即得 (3)。

## 取远端响应最大的加权镜对

用[双命中稿](dual-hit.md#记号)的 $d_u,h_u,t_u,J_u$ 和固定 $\eta$。设
$$
                  D_*=\max_{u\in W}h_u^{p_0}c_u .
$$
这里已取远端极限。$D_*\ge c_z$，若为零，(1) 由分域正关联直接成立。对只读 $J_u\cup\theta J_u$ 的任意同时翻号偶函数 $F$，有
$$
      |\ell_f(F)|\le
                 C\|F\|_\infty\frac{D_*}{h_u^{p_0} q_{1\vee t_u}} .
                                                                    \tag{4}
$$
先用有限远根 $o$，按[双命中 (2)](dual-hit.md#结论)与[镜对角控制 (1)](diagonal.md)，右边只用同一有限根下的加权最大响应。自由耗尽后，除以 $G(0,o)$ 送远根，因每一步 $W$ 有限，极限与最大值可交换。故有 (4)。

取 $\gamma>0$ 为[重叠投影 (4)](../../../20261211-ising-c4-05/third.md#重叠投影公式)的余项指数，$b$ 为滑动幂上端。先选
$$
                  P_0\gamma>2b,\qquad
                  p_0\ge\max\{1,4b(1+P_0)\}.
$$
以这个 $p_0$ 固定 (4) 的常数。取使 $D_*$ 达到的 $u$，简记 $h=h_u,t=t_u$。于是 (4) 的右边成为 $C\|F\|_\infty c_u/q_{1\vee t}$。再选充分小的常数 $\delta_0>0$，令
$$
              \delta=\delta_0 h^{P_0},\qquad l=\lfloor\delta t\rfloor .
$$
以下分两种情形，给出同一个下盖
$$
                     -\ell_f(A)\ge c\, a\, D_*/q_r .               \tag{5}
$$

## 两壁重叠

先设 $\delta t\ge2$。给出 $J_u,\theta J_u$ 的两壁。用[重叠投影 (5)](remote.md#重叠的投影)的固定壁证明，在半宽 $l$ 的小盒上投影。以 $\pi$ 表逐站积表的原零场双份独立参照律，$\omega$ 为一项积表。相对密度、中心化 $A$ 的有号密度、远端响应密度依次为
$$
 \begin{aligned}
   d(\omega)&=1+T(\omega) E_f Q_u^{\rm mir}
                                +O(\delta^\gamma q_t/q_l),\\
   U(\omega)&=-b_u T(\omega)
                                +O(\delta^\gamma a q_t/q_l),\\
   V(\omega)&= c_u T(\omega)
                                +O(\delta^\gamma c_u/q_l).
 \end{aligned}
$$
这里 $\|T\|_\infty\le C/q_l$，$E_\pi T^2\ge c/q_l^2$，$1/2\le d\le2$。第一行用 $|E_f Q_u^{\rm mir}|\le C q_t$，第二行用先前的 $A'$；第三行中两壁余项是同时翻号偶，其一致范数为 $O(\delta^\gamma q_t/q_l)$，故用 (4) 正好消去 $q_t$。这些输入只要求 $l/t$ 低于固定阈值及 $l\ge1$，由相应[有号首项 (1)](../../higher/signed.md)、[偶融合](../../fk/fusion.md)的两尺度上盖和小盒重叠平均检验，常数不依赖比值的下限。

由于 $q_t/q_r\le C h^{-2b}$，由 (3) 得
$$
        \delta^\gamma a q_t\le C\delta_0^\gamma b_u .
$$
故[分域的正向接合](remote.md#正向接合)给
$$
 \begin{aligned}
   -\ell_f(A)&\ge -E_\pi[U V/d]\\
              &\ge (c-C\delta_0^\gamma)b_u c_u/q_l^2
                \ge c' a\,q_r\, c_u/q_l^2 .
 \end{aligned}
$$
先将各交叉项和误差平方相对于实际的 $b_u c_u/q_l^2$ 计价，再取 $\delta_0$ 足够小。由 $l/r\ge c\delta_0 h^{1+P_0}$ 及滑动幂，
$$
          \frac{q_r c_u}{q_l^2}
            \ge c_{\delta_0}\,\frac{D_*}{q_r}
                         h^{4b(1+P_0)-p_0}
            \ge c_{\delta_0}\,\frac{D_*}{q_r}.
$$
这给 (5)。

## 单格重叠

剩下 $\delta t<2$。只给出一枚 $Q_u^{\rm mir}$，按同一分域正关联，用二值条件期望得
$$
       -\ell_f(A)\ge
              \frac{b_u c_u}{\operatorname{Var}_f Q_u^{\rm mir}}
                    \ge b_u c_u\ge c\,a\, q_r\, c_u .
$$
这里 $Q_u^{\rm mir}$ 在完整无场盒内，两种值都有正概率。由 $\eta h(R+1)<t+1$，有 $r h^{1+P_0}\le C_{\delta_0}$，故
$$
                        h^{p_0}\le C r^{-4b}\le C' q_r^2 .
$$
这又是 (5)。最后 $D_*\ge c_z\ge c s_f(z_*) q_r Q_r$，得 (1)。整个论证无需先给 $g_r Q_r$ 正的固定下界。

(2) 同时保留局部磁荷、高处的磁荷梯度和全场下真实反号两腿核。它不说明面上所有源的尺度速度与强度损失具有同一个精确比值，也尚未迫使切线按尺度自相似。
