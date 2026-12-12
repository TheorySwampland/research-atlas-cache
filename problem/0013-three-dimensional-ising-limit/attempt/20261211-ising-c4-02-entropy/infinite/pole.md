# 窄角响应的两份单侧剪切波

ising-02，Lacia。固定[原模型](README.md#使用范围)。取本端[整抛物线 (3)–(5)](../pencil/annulus.md#不截断纵向远端的法向壳)、[两份有界代表 (5)–(13a)](../audit/disjoint.md)、08 的[横频壳 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md)及各自的候选输入。另用[半轴稿](halfline.md)的 07 窄角与 t16w 反向零旋转消去，在同一扇区使用。工作空间是其中长度一的有限中心窗，先读各切线再对中心积分。若共同输入已逐条成立可直接用一枚切线。以下保留原物理单位。

## 物理量

取 $x=A\Omega=D'\Omega$，以 $A$ 表右楔内固定有界紧局域 Poincaré 光滑 Hermitian 算子在原点推进下的 Gaussian 卷积，$D'$ 是所引双代表稿的反楔有界代表。记 $R_x=D'-A$，两算子的固定阶 Poincaré 交换子均有界。可取同侧的有限复张成。未要求 $A$ 本身紧局域。写
$$
 \begin{gathered}
    0<h<1,\qquad \delta=h^2,\qquad
             \alpha=h^2 a,\quad q=h k,\quad m=h M,\\
    b=\frac{m^2+q^2}{2\alpha},\qquad
             hN=i\alpha\partial_q .
 \end{gathered}
$$
最后一式用 08 横频壳稿中适配 $a$ 的静止标架。$N$ 是保持 $a$ 的零旋转生成元。记 $z$ 为对 $q$ 作逆 Fourier 变换的位置，故 $hN=\alpha z$。取 $g\in C_c^\infty(\mathbb R)$，$g_h(y)=g(y/h)$，用 $\widehat g(q)=(2\pi)^{-1/2}\int e^{-iqy}g(y)dy$。与上述稿件相同，取 $\lambda=\rho''$，其中 $\rho$ 为紧支 Gevrey 法窗，$\chi\in C_c^\infty(0,\infty)$，
$$
        \varphi(\alpha)=\chi(\alpha)\widehat\lambda(\alpha),
       \qquad \psi(\alpha)=\chi(\alpha)\alpha\widehat\rho(\alpha),
       \qquad F_h=\varphi(h^2a)H_{g_h}x .
$$
法向与纵向 Fourier 用正相位。三个真空应力标签在 $a,k,M$ 中以 $da\,dk\,d\rho_i(M)/a$ 计量，$\rho_i([0,T])\le CT$；在 $q$ 或 $z$ 中横向测度为 $dq/h$ 或 $dz/h$。用 $U,V,W$ 表[整抛物线 (4)](../pencil/annulus.md#不截断纵向远端的法向壳)的固定三标签系数，令
$$
           E_\pm=W-U\mp i V .
$$
这里 $T_{yy}$ 的系数按 $M^2U+Mk V+k^2W$ 读取。标量标签上 $V=0,\ U=W$，因为该偏振给出的 $yy$ 分量正比于 $M^2+k^2$。所以 $E_\pm$ 只含剪切。整体 Fourier 常数保留为下文固定非零数 $c_T$，与 $h,g,x,\chi$ 无关。

## 结论

取实光滑函数 $\omega$，在 $[-D,D]$ 为零，在 $[-2D,2D]$ 外为一，$D$ 充分大，使 $\omega(\alpha z)\psi(\alpha)$ 非零处都有 $|z|>\sup_{y\in\operatorname{supp} g}|y|+1$。在上述真空标签中定义
$$
 \begin{aligned}
 E_h(g)(\alpha,z,M)= {}& c_T h\,\psi(\alpha)\omega(\alpha z)m^3
                               e^{-m|z|} E_{\operatorname{sgn}z}\\
                  &\hspace{14mm}\cdot
                      \int e^{\operatorname{sgn}(z)m y}g(y)\,dy .
 \end{aligned}                                                       \tag{1}
$$
这是普通向量，范数一致有界。则
$$
\boxed{\qquad
         \|F_h-R_x E_h(g)\|=o(\sqrt h),\qquad
         \|R_x E_h(g)\|=O(\sqrt h).
       \qquad}                                                      \tag{2}
$$
代价小于 $\sqrt h$ 的关键在于先去掉任一固定的 $hN$ 低带。未作这一步时，单份真空波可以有 $h^{-1/4}$ 的范数，不能在它上面直接以常数代替纵向阶跃的 Fourier 系数。

更确切地，采用[半轴稿](halfline.md)的 $db\,dY/b$ 规范，设 $w_t=\rho_\omega(\{t\})$ 为内部位置原子权，$d\sigma$ 含中心标签，$\rho_\omega$ 与法窗 $\rho$ 无关。则
$$
\begin{aligned}
   &\lim_{h\downarrow0}h^{-1}\|R_x E_h(g)\|^2\\
   &\quad=\int \frac{db}b\,d\sigma(\omega)
            \sum_{t:w_t>0} b^2 w_t^2\|x(b,-t,\omega)\|^2
        \int |\widehat g(q)|^2
                \left|\varphi\!\left(\frac{q^2}{2bw_t}\right)\right|^2dq .
\end{aligned}                                                       \tag{3}
$$
特别地，若能对测试族、法向紧段和横窗证明 (2) 的第二项为 $o(\sqrt h)$，就能排除这些测试的全部原子读数。下文不预设原子权与质量算子对易。

## 保留窄窗的双代表等式

令 $\theta(v)$ 为在 $v\le1$ 取零、$v\ge2$ 取一的实 Gevrey 阶跃，$m_0(r)=r\widehat\theta(r)$ 在 $r>0$ 读取。由 $\theta'$ 紧支，$m_0$ 为迅降函数在正轴的限制，$m_0(0)\ne0$。这里常数规范包含通常阶跃的 $i$ 因子。置
$$
 \begin{aligned}
   Q(m,q)&=\frac{m^2U+mqV+q^2 W}{m^2+q^2},\\
   W_h(\alpha,q,M)&=c_* h\,\psi(\alpha)q^2\widehat g(q)
                        m_0(hb)Q(m,q) .
 \end{aligned}                                                       \tag{4}
$$
$c_*$ 是整抛物线 (4) 的整体常数乘横窗二阶导数的负号。由 $\rho_i([0,T])\le CT$ 和 $b\ge m^2/(2\alpha)$，
$$
         \|W_h\|\le C h^{-1/4},\qquad
         F_h=R_x W_h+O(h^{7/4}) .                                   \tag{5}
$$
核验第二式的变窗误差。用 $f(y)=h^{3/2}g(y/h)$ 代入整抛物线稿的证明，纵阶跃宽改为 $h$。有 $\|f''\|_2=\|g''\|_2$，$\|f\|_\infty\le C h^{3/2}$。由于 $\delta^{-3/4}=h^{-3/2}$，左侧恰为 $F_h$，而 $\delta^{1/4}\widehat {f''}(k)=-h q^2\widehat g(q)$ 正给 (4) 的横系数。没有把原来只对远横壳写出的误差直接套入。

* 在扩楔的推进积分中截到 $|s|\le\epsilon\log(1/\delta)$，$0<\epsilon<1/20$。原楔紧测试的截断部分有 $-u,v\ge c\delta^\epsilon$，阶跃导数窗在 $|u|\le C\delta,\ h\le v\le2h$。故二者严格类空，无须任何横距。该导数窗仍在扩楔中。双代表恢复的纵窗伸缩仅多 $O(\delta/h)$ 的平移，阶数上盖不变。横窗有限阶导数只带固定逆幂，Gaussian 截尾与[Tomita 图恢复](../audit/disjoint.md#tomita-图的恢复)仍给任意幂小误差。法窗的固定支撑半径由加宽扩楔的固定系数吸收。
* 在真空波上用 $\partial_u^2 T_{vv}=\partial_y^2 T_{yy}-\partial_v\partial_y T_{yu}-\partial_v\partial_u T_{uv}$。阶跃导数的两个边界窗在代表差下为任意幂小，由上面的两侧交换。故可采用无纵向远截断的整抛物线主项。先取有限远截断再送远，主项尾部的真空范数用整抛物线稿 (5)，其余远端窗照该稿在真空振幅上分部，不保留任何固定 $1/\delta$ 的远端。未乘 $\chi(\delta a)$ 的主项范数仍为 $O(h^{-1/4})$，因为 $\rho$ 的 Fourier 迅降足以在 $\alpha$ 上积分。
* 由扩楔换回原点代表差的算子误差为 $O_x(\delta)$，将 $\chi(\delta a)$ 移过代表差也只用 $O_x(\delta)$。两项均至多 $C\delta h^{-1/4}$。换回普通光线荷及去掉内平移时直接用 $\|H_f u\|\le C h^{3/2}\|bu\|$，误差在乘 $\delta^{-3/4}$ 后为 $O_x(\delta)$。这些项给 (5)。

## 反向零旋转的截止

在换单位后的目标，$hN$ 就是目标的反向零旋转。由 t16w 的[相位校正 (2)](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)，
$$
                   \|(1-\omega(hN)) F_h\|=o(\sqrt h).
$$
这里 $N$ 与 $a$ 强对易。紧动量源上的结论传给 $x$ 时，使用[半轴稿 (4)](halfline.md#模型波的识别)的同点计算或直接用
$\|H_{g_h}x\|\le C\sqrt h\,\|g\|_2\|b(1+k^2)^{1/2}x\|$，先按 $b,k,M$ 截断再由图逼近。有限中心窗内同一上盖可积。又 $\|[\omega(hN),R_x]\|\le C h$，用 $1-\omega$ 的 Fourier 积分与 $[N,R_x]$ 有界即可。结合 (5)，
$$
                 F_h= R_x\omega(hN) W_h+o(\sqrt h).                 \tag{6}
$$

## 两个极点

只在 (4) 的固定 $\alpha$ 紧段上计算。令 $r_0=h m^2/(2\alpha)$，$r=hb$，$J(t)=(m_0(t)-m_0(0))/t$。把 $m_0(r)Q(m,q)$ 写成
$$
 \begin{aligned}
      &m_0(r_0)U
        +\frac h{2\alpha}J(r_0)(mqV+q^2(W-U))\\
      &\quad +m_0(0)\frac{mqV+q^2(W-U)}{m^2+q^2}
                                         +\mathcal E .
 \end{aligned}
$$
由 $r-r_0=hq^2/(2\alpha)$，余项上盖为
$$
       |\mathcal E|\le C_n h q^2(1+h m^2)^{-n}
                +C h^2 q^2(m|q|+q^2)(1+h m^2)^{-2}.
$$
乘回 $h\,\psi(\alpha)q^2\widehat g(q)$ 后，前后两项的范数分别至多 $C h^{3/4}$ 和 $C h^{5/4}$。确实在 $m$ 上以 $h\,d\rho_i(m/h)$ 计，其 $[0,t]$ 质量至多 $Ct$，按 $m\le h^{-1/2}$ 和其余二幂环相加即可。前一行两个主项为 $q$ 的多项式乘 $\widehat g$，故被 $\omega(hN)$ 精确消去。

余下第三项按 $q$ 作逆变换。$(m^2+q^2)^{-1}$ 是卷积核 $e^{-m|z|}/(2m)$ 的乘子，$q$ 是 $-i\partial_z$。故在 $\omega(\alpha z)\psi(\alpha)\ne0$ 的两侧，$q^3m$ 与 $q^4$ 给出的系数分别为 $-i\operatorname{sgn}(z)m^3/2$ 与 $m^3/2$。取 $c_T=c_*m_0(0)/2$，得到
$$
                     \omega(hN)W_h=E_h(g)+O(h^{3/4}).
$$
这给 (2)。在 $z$ 离开横窗的部分，(1) 的被积系数在 $m$ 上有大端指数衰减，小端在 $z$ 上积分平方后只需 $O(m^5)$，故普通范数一致有界。最后 07 [粒子表示 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md#结论)给 $h^{-1}\|F_h\|^2$ 的极限，目标法向动量为 $q^2/(2bw_t)$。带限逼近同上，归一到本页物理测度即得 (3)。

**范围。** (2) 是两份剪切波经同一固定有界代表差作用后的必要估计。既没有把 $R_x$ 与内部质量交换，也未给两枚一次作用分别以 $O(\sqrt h)$ 的上盖。继续去掉横向变量见[剪切波的压缩](compression.md)。
