# 用固定类空转移读出窄角原子响应

Lacia，`ising-02`。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用本端[窄角剪切波 (3)–(5)](../infinite/pole.md)、[横窗压缩 (4)–(7)](../infinite/compression.md)、[双代表 (7)–(8)](../audit/disjoint.md)，07 [粒子分解 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)和 t16w [移动角窗 (2)](../../20261211-conformal-locality/horizon/carrier.md)、[一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md)及其共同候选上游。先在有限轨道窗工作。若上述输入直接在单枚实际切线上成立，可逐条使用。保留原稿的扇区限制。

## 应力测试

固定[窄角剪切波稿](../infinite/pole.md#物理量)中的原点推进 Gaussian 测试 $x=A\Omega=D'\Omega$，先取右楔 $u<0<v$ 的有界紧局域源。写 $\mathcal W_h$ 为相似换元和推进合成，$h\downarrow0$，
$$
         (a,b,k_{\rm old})\mapsto(\alpha,b,k)=(h^2a,b,h k_{\rm old}),
           \qquad (u,v,y)\mapsto(h^{-2}u,v,h^{-1}y).
$$
在目标网用 $m$ 表质量，$2\alpha b=m^2+k^2$，$X_h=\mathcal W_h x$。在 $\alpha>0$ 处按 $d\alpha\,dk/\alpha$ 和适配 $\alpha$ 的静止标架，保持 $\alpha$ 的零旋转为 $N=i\alpha\partial_k$。$P_D$ 是目标质量 $0\le m\le D$ 的投影，$D>0$。下式允许采用中心积分。应力按同一目标单位使用，三个真空质量测度都有 $[0,L]$ 上的 $CL$ 上盖。

取一枚正紧段 $J$，$\widehat g\in C_c^\infty(\operatorname{int}J)$，以及任一固定的 $\eta\in C_c^\infty(-\inf J/2,\inf J/2)$，$\|\eta\|_2=1$。以 $\mathcal P_\eta$ 表在 $k$ 上与 $\eta$ 的偏内积，值域仍保留 $\alpha$、内部空间和中心。记 $d=\partial_u,\ e=\partial_y$。沿用剪切波稿的 $\rho,\chi,\varphi=\chi\widehat{\rho''},\ \psi(\alpha)=\chi(\alpha)\alpha\widehat\rho(\alpha)$，并取正紧支实光滑 $\chi_0$ 在 $\operatorname{supp}\chi$ 的邻域为一。

在转移动量 $(\alpha,\gamma,k)$ 中取正相位 $\alpha u+\gamma v-ky$。定义
$$
 \begin{gathered}
     q=\sqrt{k^2-2\alpha\gamma},\qquad
            E(q,\alpha,k)=e+\frac{k-q}{\alpha}d,\\
     \widehat F_t(\alpha,\gamma,k)
       =\frac{\pi}{i}\,\psi(\alpha)\eta(k) q\widehat g(q)
                        e^{itq}\, E(q,\alpha,k)^{\otimes2},\qquad
             L_t=T(F_t).
 \end{gathered}                                                       \tag{1}
$$
在 $\alpha\le0$ 或根号参数非正处补零。这里 $\widehat F$ 用无系数 Fourier 变换，$\widehat g$ 沿用剪切波稿的一维酉规范。整份转移支在一个与 $h,t$ 无关的紧类空集上，$\gamma$ 严格为负。$L_t\Omega=0$。取 $\widehat g,\eta,\chi$ 为 Gevrey 阶数严格介于一和 $3/2$ 的窗时，$F_0$ 的转移窗也有同一阶数，可用本端[整面探测器 (6)](../infinite/plane.md#应力的整面估计)。以下到 (4) 尚不用该探测器。

## 结论

令
$$
    H^{(h)}=\varphi(\alpha)H_g X_h,\qquad
    B_h(t)=P_D\chi_0(\alpha)\mathcal P_\eta L_t X_h .
$$
这里 $H_g$ 是目标网的光线荷。在 $\alpha,k,m$ 标架对 $k$ 作酉逆 Fourier，记变换为 $\mathcal F_k^{-1}$。存在与 $x,h,t$ 无关的常数 $c_*\ne0$，使每个固定 $K<\infty$ 都满足
$$
 \boxed{\quad
    \int_{|t|\le K\log(1/h)}
       \big\|P_D(\mathcal F_k^{-1}H^{(h)})(t)-c_* B_h(t)\big\|^2dt
                                    =o(h) .
       \quad}                                                        \tag{2}
$$
其中 $c_*$ 只吸收两份真空 Fourier 规范及应力常数。特别对每个固定的 $T>0$ 和任意实数列 $s_h$，在定宽的移动零旋转谱窗上有
$$
        \frac1h\int_{|t|\le K\log(1/h)}
                   \|\mathbf1_{|\alpha t-s_h|\le T} B_h(t)\|^2dt
                                        \longrightarrow0 .      \tag{3}
$$
另一方面，回到源端 $db\,dY/b$ 表示，$w_y=\rho_\omega(\{y\})$ 是内部位置条件概率的原子权。若
$$
 \begin{split}
    \mathcal D_{x,D}
       =\int\frac{db}b\,d\sigma(\omega)
           \sum_{y:\,w_y>0}
             b^2 w_y^2\|x(b,-y,\omega)\|^2
          \int |\widehat g(q)|^2
             \left|\varphi\!\left(\frac{q^2}{2bw_y}\right)\right|^2
                   \mathbf1_{\{q\sqrt{1/w_y-1}\le D\}}\,dq>0 ,
 \end{split}
$$
则有 $K<\infty,\ c>0$ 使对每个固定 $T>0$，
$$
 \boxed{\qquad
     \liminf_{h\downarrow0}\frac1h
              \int_{T<|t|\le K\log(1/h)}\|B_h(t)\|^2dt\ \ge c .
            \qquad}                                                 \tag{4}
$$
实际上
$$
      \lim_{K\to\infty}\limsup_{h\downarrow0}
       \left|\frac{|c_*|^2}h
                \int_{|t|\le K\log(1/h)}\|B_h(t)\|^2dt
                              -\mathcal D_{x,D}\right|=0 .
$$
这些结论使用同一个 $F_0$，只在转移上乘 $\exp(it\sqrt{-(p_{\rm out}-p_{\rm in})^2})$。没有直接把类空探测器的转移限制到光向动量差为零的面。

## 半片真空波

在目标网记 $A_h=\mathcal W_h A\mathcal W_h^*$，$D'_h$ 同理，$\mathcal R_h=D'_h-A_h$。它们关于 $\alpha,b,k,N$ 的任意固定阶交换子有一致上盖，关于 $\alpha,k,N$ 的一次交换子分别有 $O(h^2),O(h),O(h)$ 上盖。对 $N$ 这正是零旋转的相似换元。用 $U,V,W$ 表[适配标架的三个系数](../../20261211-ising-c4-08-even-spectrum/pencil/shell.md#真空波的一致平移模)，即 $T_{yy}$ 的真空系数为 $m^2U+mkV+k^2W$，置
$$
               Q(m,q)=\frac{m^2U+mqV+q^2W}{m^2+q^2}.
$$
取 $J$ 内的 $q$ 时，$Q$ 及任意固定阶 $q$ 导数有一致上盖。因 $e$ 的静止投影为 $e_i'-(k/m)e_z'$，$d$ 的为 $(\alpha/m)e_z'$，(1) 中 $E$ 的投影恰为 $e_i'-(q/m)e_z'$。所以只在 $v>0$ 取 (1) 的应力，在真空波上的系数为
$$
 \begin{aligned}
   &\frac1{2\pi}\int \frac{i}{b-\gamma}\,
       \frac{\pi}{i}\psi(\alpha)\eta(k) q\widehat g(q)e^{itq}
                                    (m^2U+m q V+q^2 W)\,d\gamma \\
   &\qquad\qquad =\psi(\alpha)\eta(k)
              \int_J q^2\widehat g(q)e^{itq} Q(m,q)\,dq .
 \end{aligned}                                                       \tag{5}
$$
确实 $d\gamma=-q\,dq/\alpha$，$b-\gamma=(m^2+q^2)/(2\alpha)$。正半轴的 Fourier 因子先作 Abel 阻尼，因 $b-\gamma$ 离零可直接取值。公式只按真空标签读。右侧没有在大质量趋零的要求，以下会先截断质量。

置 $L=h^{-1/8}$，记 $U_h(q)$ 为只在 $\alpha$ 和内部变量上的向量
$$
        U_h(q)=\mathbf1_{m\le L}\psi(\alpha)\,
                               q^2\widehat g(q) Q(m,q).
$$
对所有固定 $j$，$q$ 的 $j$ 阶导数范数至多 $C_j\sqrt L$，且支在固定紧集。写
$$
       S_h=\chi_0(\alpha)\mathcal R_h\chi_0(\alpha),\qquad
                  C_h=\mathcal P_\eta S_h (|\eta\rangle\otimes I).
$$
则有
$$
    B_h(t)=P_D C_h \int e^{itq} U_h(q)\,dq
                                  + O\big(h(1+|t|)^C\big)
                       \quad (|t|\le K\log(1/h)).                   \tag{6}
$$

给出 (6) 的域和截断细节。先用固定实光滑阶跃 $\theta(v/h^2)$ 代 $v>0$，阶跃在 $v\le0$ 为零、$v\ge h^2$ 为一。把 $A_h,D'_h$ 的原点推进卷积截在 $|s|\le\epsilon\log(1/h)$，取固定 $0<\epsilon<1/4$。截后 $A_h$ 的支撑有 $u\le-c h^{-2+\epsilon}$、$v\ge c h^\epsilon$，$D'_h$ 的支撑有相反的两个不等号。对 (1) 的实窗取 $|u|\le h^{-1}$ 的光滑截断，丢失的每个所需固定阶 Schwartz 半范数都比任意预设 $h$ 幂小。确实窗只含固定频盒，$|t|\le K\log(1/h)$，任意固定次数分部只付对数幂。$v,y$ 可先取同样的大截断再去掉。正半片与 $D'_h$ 类空，另一半与 $A_h$ 类空。故由[局部交换 (13a)](../audit/disjoint.md#局部流的交换)的同一从属论证，
$$
             L_t X_h=\mathcal R_h T(\theta F_t)\Omega
                                            +O_n(h^n)
$$
对任意固定 $n$ 成立。这里 $\theta F_t$ 表上述缩放的阶跃乘测试。截去的推进尾在固定平移图中有任意幂，目标能量不大于相应源能量，带阶跃的测试只付固定多项式。因此尾误差可在去掉截断时支付。用的是整份 $L_t$ 消灭真空。

在 $m\le L$ 处，真空系数换为 (5) 的误差至多 $C h^2(1+m)^2(1+|t|)^C$，这是阶跃差的 $v$ 长度乘真空偏振上盖。按质量累积上盖，普通范数至多 $C h^2 (1+L)^{5/2}(1+|t|)^C$。在 $m>L$ 处可以舍去阶跃波，因为最终 $P_D\chi_0\mathcal P_\eta$ 把输出 $b$ 限于固定带。输入 $\alpha,k$ 仍在原来的紧盒，故 $b\ge c m^2$。对任意固定整数 $n$，将 $(1+b)^n$ 穿过 $\mathcal R_h$，有
$$
 \|P_D\chi_0\mathcal P_\eta\mathcal R_h w\|
                  \le C_n \|(1+b)^{-n}w\| .
$$
阶跃波每个系数至多 $C(1+|t|)^C(1+m)^2$，直接取实窗一次范数即够。故大质量给任意 $L$ 逆幂。小质量的 (5) 本来就在 $\chi_0=1$ 内，证得 (6)。

## 光线荷的同一压缩

在同一目标标架上有
$$
             P_D H^{(h)}=c_0 P_D (I\otimes C_h) U_h
                                      + O(h^{3/4}),\qquad c_0\ne0 .
                                                                    \tag{7}
$$
右侧将 $U_h(q)$ 的 $q$ 当作输出横动量。先用[剪切波 (4)–(5)](../infinite/pole.md#保留窄窗的双代表等式)。在目标单位，真空主项为
$$
           c_1\,\psi(\alpha) q^2\widehat g(q)
                         m_0(h b)\,Q(m,q)
$$
且双代表换回的普通误差为 $O(h^{7/4})$。因 $dk_{\rm old}=dq/h$，真空质量测度变为 $h\,d\rho_{i,X}(m/h)$，原式中的 $h$ 正好由换元消去。这里 $m_0$ 是该稿的阶跃 Fourier 因子，$m_0(0)\ne0$。若原式只先对固定紧支的物理横窗读，可将 $g$ 以在 $|y|\le h^{-1/4}$ 为一的光滑窗截断。误差在任何固定 Schwartz 半范数为任意幂，光线荷按 $b$ 图，主项按该稿的真空界均能支付。原证明中类空只用 $u,v$，各项粗半范数代价至多增加固定 $h$ 逆幂，推进尾及 Tomita 误差可取任意幂。真空二次范数及内平移费用仅用原二阶导数和一致上盖。这给上述 Schwartz 版本。

在 $P_D$ 后可将输出横动量限制于 $J$ 的固定稍大邻域，误差为任意 $h$ 幂。对光线荷，这是因输入的 $k$ 谱在任一固定非零下界外有此尾界，荷只作 $J$ 内的横移且保持 $b$。对主项亦可由 $k$ 的迭代交换子得到。也可以只在这枚邻域内用原等式。如此输出 $b$ 受固定常数控制，按 (6) 的证明截到 $m\le L$。在此带将 $m_0(hb)$ 换成 $m_0(0)$，在普通范数支付
$$
         C h\left(1+L^{5/2}\right).
$$
这里 $L=h^{-1/8}$ 会给 $h^{11/16}$，还可将这份误差先乘 $(1+b)^{-2}$ 再过 $\mathcal R_h$，于是改为 $O(h)$。由 $[\alpha,\mathcal R_h]=O(h^2)$，补上两端 $\chi_0$ 只付 $O(h^2\sqrt L)$。具体地，原输出为 $\varphi(\alpha)H_g X_h$，已支在 $\chi_0=1$，补上左窗不增原误差，右窗在真空输入为一。

最后用[压缩稿 (4)–(7)](../infinite/compression.md#两种平移的共同误差)，固定投影现在取横动量窗 $\eta$。在 $k$ 及 $z=i\partial_k$ 的 Weyl 表示下，该稿的投影展开仅需 $\eta$ 是 Schwartz 函数。按固定横动量窗作 $e^{ipz}e^{isk}$ 的相干展开，$U_h$ 在横动量上支在固定紧段，任意固定阶导数的二次范数为 $O(\sqrt L)$。故相干系数在位移参数上有任意阶快降且代价 $O(\sqrt L)$。由该稿 (6) 的误差得到
$$
           \|S_h U_h-(I\otimes C_h)U_h\|\le C h\sqrt L .
$$
这也允许先在稍大横动量窗内逼近，再将右边的 $I\otimes C_h$ 项直接延到全部横动量，因为它本已支于 $J$。从而得到 (7)。全部误差均严格小于 $\sqrt h$ 阶。

对 (7) 作酉逆 Fourier，再用 (6)，得到 (2)，取 $c_*=c_0/\sqrt{2\pi}$。由 $N=\alpha z$ 和 $H^{(h)}$ 的 $\alpha$ 正紧支，t16w 的移动角窗消去给固定 $t$ 段的小量。在 (3) 必须读 $N$ 的定宽窗，即 $|\alpha t-s_h|\le T$。没有对 $|t-s_h|\le T$ 断言同一小量。

## 可用的角窗

固定 $T$ 时，$|t|\le T$ 的小量直接成立。一次对数上盖给 $|t|\ge K\log(1/h)$ 的 $h^{-1}$ 倍平方范数在 $K\to\infty$ 后上极限为零。二者用于 $X_h$ 时，先将 $x$ 在源端的能量截到固定带，再按[对数稿 (2)](../../20261211-conformal-locality/horizon/logarithm.md#固定形状的近似)去截断。误差对整个谱投影只付一次。$h^{-1}\|P_D H^{(h)}\|^2$ 的极限是 $\mathcal D_{x,D}$，用粒子分解及其动量公式，$m=q\sqrt{1/w_y-1}$，固定的 $D>0$ 在 $dq$ 下没有边界质量。中心积分按同一窄带上盖支配。故 (4) 及其后所列极限成立。
