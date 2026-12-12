# 小窗极限中的条件投影

**条件定理。** 固定任一实际归一磁切线 $X$。采用[远参考 (1)–(6)](far.md)、[严格正性 (1)](pin.md)、03 [点标记 (1)–(9)](../../20261211-ising-c4-03-even-channel/mark.md)、[两点合并 (1)–(3)](../../20261211-ising-c4-03-even-channel/fusion.md)、05 [远表补全](../../20261211-ising-c4-05/energy/profile.md#远表补全)、[相对梯度 (1)–(3)](../../20261211-ising-c4-05/energy/rank.md)和 t16v [格片条件比较 (2)–(3)](../../20261211-tangent-uniqueness/fk/subplane.md)及其候选输入。$Q_R$ 为随水平位置移动的参考 $H_x^R=A_R^x$ 的一次标记，二次标记均值密度为 $e_R$，$\mu$ 表 $R=1$ 时原点的**二次**穿孔律 $\mu_{2,0}$。下文区分面方片 $S_s=(-s,s)^2$ 和随机测度 $Q_s$。

## 结论

设 $S$ 是含 $S_s$ 的固定面区域，取有限矩形组合，可无界。记 $P_S$ 为给出 $S$ 的磁记录后的条件期望。取
$$
 \begin{aligned}
   \mathcal B_\circ
     &=\overline{\bigcup_{\epsilon>0}
               L^\infty(\xi_{S_\epsilon^c})}^{\,L^\infty(\pi)},\\
   \mathcal H_* &= L^2(e_1\mu),\qquad
   \mathcal L_X(f)=\iint f(x)\overline{f(y)}\ell_X(|x-y|)\,d^2x\,d^2y .
 \end{aligned}
$$
$\mathcal B_\circ$ 到 $\mathcal H_*$ 用指定的孔外逼近映入，因每张孔外律与原面相应限制等价。其像稠密。05 [单点能量空间](../../20261211-ising-c4-05/energy/potential.md)在点 $0$ 的向量 $v_0(F)$ 由 03 点标记 (4) 等距嵌入为 $D_0F\in\mathcal H_*$。不要求整个 $\mathcal H_*$ 均由这种梯度张成。

有保持 $\mathcal B_\circ$ 的正交投影 $\mathsf P_S$ 于 $\mathcal H_*$，对 $S\subset T$ 有
$\mathsf P_S\mathsf P_T=\mathsf P_T\mathsf P_S=\mathsf P_S$。设 $f$ 非零、光滑紧支，$f_h(x)=h^{-2}f(x/h)$，$\lambda_h=\sqrt h\,g_X(h)$。则对每个 $a\in\mathcal B_\circ$，
$$
 \boxed{\begin{aligned}
 \frac{\|a Q_1(f_h)\|_{L^2(\pi)}^2}
      {\lambda_h^2\,\mathcal L_{X_{[h]}}(f)}
          &\longrightarrow \|a\|_{\mathcal H_*}^2,\\
    \|P_S(a Q_1(f_h))-(\mathsf P_S a) Q_1(f_h)\|_{L^2(\pi)}
          &=o(\lambda_h) .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\mathsf P_S a$ 取下文给出的 $\mathcal B_\circ$ 代表。允许复窗。对 $a$ 的上确界和孔外逼近误差有共同控制时，收敛一致于切线。特别地
$$
  \frac{\|(1-P_S)(a Q_1(f_h))\|_{L^2(\pi)}^2}
       {\lambda_h^2\,\mathcal L_{X_{[h]}}(f)}
             \longrightarrow \|(1-\mathsf P_S)a\|_{\mathcal H_*}^2.
                                                                    \tag{2}
$$
式 (2) 是把一次标记的小窗预测误差改到二次穿孔律上计算。通常的 $\mu$ 条件期望不能直接代替 $\mathsf P_S$，所需的变权见 (5)。

## 两个近根的合并

先令 $a$ 只读固定孔 $S_\epsilon$ 外。对 $x,y$ 都在 $f_h$ 的支撑，按 03 合并 (2)–(3)，有
$$
   E_\pi[|a|^2 Q_1(dx)Q_1(dy)]
     =e_1\ell_X(|x-y|)
      \left[\int |a|^2d\mu_{2,x}+o_\epsilon(1)\right]d^2x\,d^2y .
$$
余量对 $a$ 的单位球和小窗中的几乎所有位置一致。这里用了[远参考 (1)](far.md)把 $\ell_{X,1}$ 换成 $\ell_X$。还可把 $\mu_{2,x}$ 换为 $\mu$。具体地，先用宽度 $b=\sqrt h$ 的 $W_{2,b}$，两点标记律对孔外权均只有 $O((b/\epsilon)^\eta)$ 的相对误差。再把 $x$ 移至零，小窗系数的相对变化至多 $C|x|/b$，远参考相对变化至多 $C|x|$。对前者，用平移所致的有号窗差由 $C|x|/b$ 倍稍宽正窗控制，清洁 Harnack 允许在协方差中换回原窗。远参考同理。故不要求 $a$ 对平移连续。

对窗积分，用 $\ell_X(h r)=h g_X(h)^2\ell_{X_{[h]}}(r)$ 及
$\mathcal L_Y(|f|)\le C_f,\ \mathcal L_Y(f)\ge c_f>0$，后者由[正源检验](pin.md)。得 (1) 第一行。对任意 $a\in\mathcal B_\circ$，用该式 $a=1$ 的上盖作上确界逼近即可。

## 共用局部参考

设 $0<\delta\ll s\wedge1$，写
$$
     c_\delta(x)=\frac{dQ_1}{dQ_\delta}(x)
        =\lim_{\epsilon\downarrow0}
            \frac{\Gamma_\xi(A_\epsilon^x,A_1^x)}
                 {\Gamma_\xi(A_\epsilon^x,A_\delta^x)},\qquad
                   c_\delta=c_\delta(0).
$$
对固定 $\delta$ 和紧片，系数有确定正下界、有限上界及水平 Hölder 模，$c_\delta\in\mathcal B_\circ$，由 03 点标记 (3) 和参考变换。两份共用 $S$ 的记录、外部条件独立补全，记为 $\xi,\xi'$。以下相对比较使用 $x\in S_{s/4}$，
$$
 \begin{split}
     Q_\delta'(dx)&=[1+O((\delta/s)^p)]Q_\delta(dx),\\
   \frac{c_{\delta'}(\xi')/c_{\delta'}(\xi)}
        {c_\delta(\xi')/c_\delta(\xi)}
          &=1+O((\delta/s)^p)
                           \qquad(0<\delta'\le\delta),\qquad p>1 .
 \end{split}                                                       \tag{3}
$$
可把 $p$ 换成任意有效的固定正幂，下文只用它为正。

说明 (3) 的一致性。在格上先用 $\Gamma_\xi(A_\epsilon^x,A_\delta^x)$，$\epsilon\ll\delta$。将近端预测至半宽 $c\delta$ 的侧顶面，减去底面常数、取出振幅 $U$ 后留下有界读数 $I$。另一端用同尺度清洁小壳有界代表。两份记录上 $I,U$ 及代表一样，且整份协方差在两记录上都至少为 $c' U$，按点标记 (5) 和同尺度比较。由 05 远表补全，围住两端的较大固定倍 $\delta$ 半盒侧顶面，在两记录上的边际密度比为 $1+O((\delta/s)^p)$。因此归一以后的协方差绝对变化为该阶，原协方差相对变化为该阶。也可只用 t16v 格片条件比较得幂 $\alpha$。固定所有宽度后，以整面投影和 $S$ 的片投影强收敛传递到两份补全。具体地，该相对比较允许先对条件均值写出同阶双向上下界，传递后再比较两个样本。

对第一行，将协方差乘一次归一系数，按可数非负位置测试传到随机测度。对第二行，将 $\delta'$ 和 $\delta$ 的有限宽协方差相除，固定两个正参考，按梯度比值的收敛传到 $x=0$。特别地固定一枚 $\delta_0\ll s\wedge1$ 与所有较小 $\delta$ 比较，得
$$
                C_s^{-1}\le c_\delta(\xi')/c_\delta(\xi)
                                                \le C_s .           \tag{4}
$$
无需 $c_\delta$ 自身在 $\delta\downarrow0$ 有共同下界。

## 变权投影

对 $a\in\mathcal B_\circ$ 定义
$$
 \boxed{\qquad
  \mathsf P_S^\delta a=c_\delta^{-1} P_S(c_\delta a),\qquad
  \mathsf P_S a=\lim_{\delta\downarrow0}\mathsf P_S^\delta a
                                             \quad\text{于 }\mathcal B_\circ .
 \qquad}                                                           \tag{5}
$$
由 (3)–(4) 作用于两份记录的条件平均，极限在上确界范数中成立，误差至多 $C_s(\delta/s)^p\|a\|_\infty$。为核对 $\mathcal B_\circ$，只需说明 $P_S$ 保持这一代数。若 $b$ 只读 $S_\epsilon$ 外，先给出 $S\setminus S_\epsilon$，再给出 $S_\epsilon$ 后对 $S^c$ 的条件律相对变化为 $O((\epsilon/s)^\alpha)$，由格片条件比较。因此 $P_S b$ 与 $P_{S\setminus S_\epsilon} b$ 的上确界距离为该阶乘 $\|b\|_\infty$。可任意缩小 $\epsilon$，再取闭包即得。对固定 $s$ 及共同上确界、共同孔外逼近误差的 $a$，(5) 的极限亦有共同孔外逼近。

现证 (1) 第二行。固定 $\delta$，用 $Q_1(dx)=c_\delta(x)Q_\delta(dx)$，在两份记录中先把 $c_\delta(x)$ 换成 $c_\delta(0)$，由连续模及正下界，代价 $o_{\delta}(\lambda_h)$。接着在
$E[a(\xi')c_\delta(\xi')Q_\delta'(f_h)\mid\xi]$
中将 $Q_\delta'$ 换为 $Q_\delta$，按 (3)–(4) 费用为
$$
        C_s\|a\|_\infty(\delta/s)^p
            \|c_\delta Q_\delta(|f_h|)\|_2
                   \le C_{s,f}\|a\|_\infty(\delta/s)^p\lambda_h
                                     +o_\delta(\lambda_h) .
$$
此式右边再用一次变参考和 (1) 第一行。现在条件平均余下的是 $P_S(a c_\delta)Q_\delta(f_h)$。同样换回参考，主项正是 $(\mathsf P_S^\delta a)Q_1(f_h)$。先送 $h\downarrow0$ 后送 $\delta\downarrow0$ 得第二行。

在 (1) 对两个系数极化，$P_S$ 的对称性与压缩性传给 $\mathsf P_S$。在 (5) 的有限 $\delta$ 层已经有投影及嵌套的塔式性质，且作为上确界算子的范数统一于小 $\delta$，故在 $\mathcal B_\circ$ 上可传到极限。再由 $\mathcal H_*$ 稠密性得到正交投影及全部塔式。将 (1) 的两行合用得到 (2)。
