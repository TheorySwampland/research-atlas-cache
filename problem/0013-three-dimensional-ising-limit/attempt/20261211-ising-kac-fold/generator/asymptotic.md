# 固定片预测误差的共同首项

**条件定理。** 用[小窗条件投影 (1)–(5)](palm.md)、[正高度单环 (2)–(3)、(7)](layer.md)、[有号上盖 (1)](scalar.md)、[面磁谱 (2)–(3)](spectrum.md)、[单环 (1)–(3)](annulus.md)，t16y [固定整片预测 (1)–(7)](../../20261211-scale-rigidity/traceprobe/local.md)、[体迹单腿 (4)–(7)](../../20261211-scale-rigidity/traceprobe/bulk.md)，05 [单点势 (1)–(4)](../../20261211-ising-c4-05/energy/potential.md)及其候选前提。沿用[小窗投影](palm.md)的 $S\supset S_s,P_S,\mathsf P_S,\mathcal H_*,Q_1,\lambda_h,\mathcal L_X$。初始磁槽在原点，$V$ 是[逐槽修正](velocity.md)，$N=(1-\Pi_\mathcal M)V$。定义
$$
      q_0(z)=|z|^2/2,\qquad
      Q(t)=v_0(T_{33}(q_0,t))\in\mathcal H_* ,\quad t>0 .
$$
这里用圆括号表示 05 单点势向量。下标 $Q_1(dx)$ 仍指一次随机测度。无穷权按 05 截断。

## 结论

对任意非零复 Schwartz 窗 $f$，$f_h(x)=h^{-2} f(x/h)$，有
$$
 \boxed{\begin{split}
   C_X(S)&=\lim_{t\downarrow0}(1-\mathsf P_S)Q(t)
                                          \quad\text{于 }\mathcal H_* ,\\
   \frac{\|(1-P_S)R(f_h)\|_2^2}
             {h g_X(h)^2\,\mathcal L_{X_{[h]}}(f)}
        &\longrightarrow L_X(S):=4\|C_X(S)\|_{\mathcal H_*}^2,
                                      \qquad R=V,\ N .
 \end{split}}                                                       \tag{1}
$$
两极限一致于实际切线。特别地不要求 $f$ 有非零积分，亦不要求 $X_{[h]}$ 收敛。分母中的 $\mathcal L$ 是[远参考核](far.md)的二次型，按[严格性](pin.md)在共同正下界与有限上界之间。对 $S=S_s$，简记 $C_X(s),L_X(s)$。有
$$
 \boxed{\begin{aligned}
   \|(1-\mathsf P_S)Q(t)-C_X(S)\|
          &\le C s^{-1/2}(t/s)^\kappa &&(0<t\le s),\\
   \|C_X(S)\| &\le C s^{-1/2},
       & L_X(s)&=s^{-1} L_{X_{[s]}}(1),\\
   C_X(T)&=(1-\mathsf P_T)C_X(S) &&(S\subset T).
 \end{aligned}}                                                     \tag{2}
$$
$\kappa>0$ 固定。因此 $L_X(s)$ 随 $s$ 增大非增。若 $X$ 有尺度律则 $L_X(s)=0$。若无尺度律则 $L_X(s)>0$ 对每个充分小的固定 $s$ 成立。后一点可直接用 t16y 固定片下盖，亦可由[迹的积分公式](limit.md)取得。

## 一枚固定环

对 $d$ 为二幂，$\chi$ 为[逐槽稿](velocity.md)所取的二幂分割，写
$$
  q_{d,x}(z)=|z-x|^2\chi((z-x)/d)/2,\qquad
  Q_d(t)=v_0(T_{33}(q_{d,0},t)),\qquad
                   Q_d(0)=\lim_{t\downarrow0} Q_d(t).
$$
极限存在，$\|Q_d(t)\|\le C d^{-1/2}$，在 $0<t\le d$ 换至零高度付 $C d^{-1/2}(t/d)^\kappa$，由 05 单点势 (3)。令 $V_d$ 是[逐槽稿](velocity.md)中 $V$ 的相应档，注意原稿使用 $2q_{d,x}$。其正高度应力版本为
$$
        H_{d,t}(l)=-2\int l(x) D_x(T_{33}(q_{d,x},t)) Q_1(dx) .
$$
$D_x$ 取移动单位参考。此式先对固定 $d,t$ 使用。若 $f$ 紧支，按 $h\downarrow0$ 在 $l=f_h$ 时把 $D_x$ 及其内部的 $q_{d,x}$ 都改用中心零，代价为 $o_{d,t,f}(\lambda_h)$。理由是固定高度及固定空间支撑下，读数可用同批有界应力壳的光滑权，$D_x$ 在紧片有确定 Hölder 模，$Q_1(|f_h|)$ 的二次范数为 $O_f(\lambda_h)$。零点系数即 $Q_d(t)$ 的有界代表，且属 $\mathcal B_\circ$，按 03 点标记 (3)。故对任意有限组正高度档和确定系数，(1) 第二行在左边用 $H_{d,t}$、右边用 $(1-\mathsf P_S)Q_d(t)$ 的相同线性组合成立。这里和下文皆指先取线性组合再取范数平方，使用[小窗投影 (2)](palm.md)。

当 $h\ll d$，$0<t\le c d$ 时有
$$
 \begin{aligned}
   \|(1-P_S) V_d(f_h)\|_2
      &\le C_f \lambda_h d^{-1/2}\min(1,(d/s)^p),\\
   \|(1-P_S)(V_d-H_{d,t})(f_h)\|_2
      &\le C_f \lambda_h d^{-1/2}(t/d)^\kappa\min(1,(d/s)^p) ,
                       \qquad p>1 .                               \tag{3}
 \end{aligned}
$$
第一式是 t16y 固定片稿 (4)。第二式是[正高度单环 (2)、(7)](layer.md)按 $d$ 换元，或 t16y 体迹单腿 (6) 及其补全版本。两式只用窗的固定支撑上界和一致范数，所有加权平方估计均可在 $|f|$ 上计费，故对有号窗有效。$S$ 较大时用 $S_s$ 的误差上盖。把 (3) 用在 (1) 的有限档版本，再送各 $t\downarrow0$，得到该式也对 $V_d,Q_d(0)$ 的任意有限线性组合成立。在 $h\downarrow0$ 使用一枚固定非负概率窗及 $\mathcal L$ 的统一下盖，还得到
$$
 \begin{aligned}
    \|(1-\mathsf P_S)Q_d(0)\|
        &\le C d^{-1/2}\min(1,(d/s)^p),\\
    \|(1-\mathsf P_S)(Q_d(0)-Q_d(t))\|
        &\le C d^{-1/2}(t/d)^\kappa\min(1,(d/s)^p)
                      \qquad(0<t\le c d).                          \tag{4}
 \end{aligned}
$$

## 包含最内档的求和

首先 $\sum_d (1-\mathsf P_S)Q_d(0)$ 在 $\mathcal H_*$ 绝对收敛，范数至多 $C s^{-1/2}$。将 $Q(t)$ 在 $d\ge t/c$ 按相同分割，在 $d<t/c$ 合并为一枚光滑权 $q_{{\rm near},0}$，支撑宽 $O(t)$，有二次大小。内档
$$
   \|(1-\mathsf P_S)v_0(T_{33}(q_{{\rm near},0},t))\|
                 \le C t^{-1/2}\min(1,(t/s)^p).                   \tag{5}
$$
确实用与 $H_{d,t}$ 同样的表示，此时磁根到应力区域用竖直间隔，内档权按 $t$ 换元后有共同的光滑模板上盖。按 t16y 体迹单腿 (6) 后的首档估计可直接得到 (3) 第一行形状的正高度上盖。也可用有界壳及 05 远表补全，先将小磁窗预测至宽 $c't$ 侧顶壁，提出振幅后应力端有界，改远底面时多付 $(t/s)^p$。两磁端平方上盖和 (3) 完全相同。送 $h\downarrow0$ 得 (5)。用 (4) 及 (5) 求和，必要时缩小 $\kappa<p-1/2$，得到
$$
       C_X(S)=\sum_d (1-\mathsf P_S)Q_d(0)
$$
及 (2) 首行。塔式性质由投影嵌套及强极限给出。

对原面，在 $d\lesssim h$ 用 t16y 固定片稿 (4)，这些档除以 $\lambda_h$ 后总费用
$O_f(s^{-p}h^{p-1/2})$，因 $p>\beta$。对 $d\gg h$ 用 (3)，两端尾都可和，故可由有限档取极限得到 (1) 对紧支 $f$ 和 $V$ 成立。所有固定参数的收敛用相同的正幂及确定连续模，故统一于切线。$L_X(s)$ 的换元由该极限的分母和[逐槽稿 (2)](velocity.md)给出。取 $Y=X_{[s]}$，$h$ 换到 $h/s$ 时 $Y_{[h/s]}=X_{[h]}$，磁单位完全消去，剩 $s^{-1}$。

若 $w$ 是任意紧支在 $\overline S$ 外的光滑权且与它有正距，另有
$$
          \mathsf P_S\,v_0(T_{33}(w,0))=0 .                          \tag{6}
$$
这里 $v_0$ 取 05 分离权的极限。只须把单环中的 $q_{d,x}$ 换成固定 $w$，用固定有限多个分离档即可。由[逐槽单环 (3)](annulus.md)，原面极限与任意 $S$ 内磁多项式正交，因所有 $\phi_i$ 均在 $w=0$ 处。故 $P_S$ 作用后为零。在 (1) 的有限档证明改用 $P_S,\mathsf P_S$ 本身即得 (6)。本式不把 $\mathsf P_S$ 的像理解为只读 $S$ 的普通函数。

## 一般窗及非线性部分

对 Schwartz 窗取光滑二幂分割。内盘外每档可写为尺度 $a=1,2,\ldots$ 的固定支撑模板乘 $C_{f,M}a^{-M}$，模板一致范数有界，$a$ 取二幂，$M$ 可任意大。$ah\ll s$ 时用 (3) 及内档上盖，除 $\lambda_h$ 后费用至多
$$
           C_{s,f,M}a^{-M}\sqrt a\, g(ah)/g(h).
$$
$ah\gtrsim s$ 时直接用[逐槽稿 (2)](velocity.md)，$1/\sqrt h\lesssim_s\sqrt a$ 仍给同一上盖。因此尾部统一可去。$\mathcal L_Y$ 对相同截断由核上盖及 Schwartz 下降一致收敛，而非零 $f$ 有统一正下盖。这证明 (1) 对一般 $f$ 的 $V$ 版本。

最后 $V(f_h)-N(f_h)=\xi(l_h)$，$\widehat l_h(p)=v_X(p)\widehat f(hp)$，$v_X=1+\tfrac12 p\cdot\nabla\log c_X$。此乘子在避零环上每阶尺度导数有共同上盖，由[面磁谱 (2)](spectrum.md)。按频率 $b$ 二幂分档，逆变换受 $C_f b^2(1+b|x|)^{-3}$ 上盖，$h$ 一致。求和或直接用 $h$ 单位得
$$
                       |l_h(x)|\le C_f (h+|x|)^{-2}.
$$
在 $S_s$ 之外，各半径 $r\gtrsim s$ 档对应的磁二次范数至多 $C_f g(r)$，在无穷远可和。内区部分原本已为 $S$ 可测。因此 $\|(1-P_S)\xi(l_h)\|_2\le C_{s,f}=o(\lambda_h)$，这里使用 $\alpha>1/2$。这证明 (1) 第二行对 $N$ 也成立。

若 $L_X(s)>0$，则对任一非零的紧支避零光滑 Fourier 窗 $\widehat f$，有新的高频下盖
$$
    \int|\widehat f(hp)|^2 n_X(p)\frac{d^2p}{(2\pi)^2}
               \ \ge\ c_{X,s,f}\,h g_X(h)^2
                         \quad(h\text{ 充分小}).                   \tag{7}
$$
左边是非线性余量的二次范数平方，至少为其预测误差平方。与 t16y [高频绝对下盖](../../20261211-scale-rigidity/traceprobe/linear.md)相比，此式对每个频窗成立，右边趋无穷。它还没有给出 $n_X/c_X$ 的一致正下界。
