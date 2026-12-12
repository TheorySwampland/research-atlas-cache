# 整锥标准部分的无穷远角能流

采用[增广剖面 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)、[增广网的区域生成](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md)、[整锥标准部分](../orbit/entropy.md#整锥内的标准部分)和[长度极限](front.md)的候选前提。先在伸缩不变概率上。不要求 $K_*<\infty$。坐标为 $2du\,dv-dy^2$，共轭平移为 $a,b,k$，$p\cdot x=au+bv-ky$。

## 结论

$E\mathcal H$ 表整未来锥标准部分，$D_+$ 是该处的模生成元，$D_{\rm g}$ 是几何伸缩，$L=D_+-D_{\rm g}$。记 $S^1$ 为未来零方向，以下用
$$
    n_z=(1,z^2/2,z),\qquad
    \ell_z(x)=n_z\cdot x=v-zy+uz^2/2,\qquad
    t_z=n_z^0=(1+z^2/2)/\sqrt2
$$
参数化，补上 $z=\infty$。取 $h(z)=t_z F(n_z/t_z)$，$F$ 为实光滑圆周函数。同一 $h$ 可等价地视为整个未来零锥上的一次齐次函数。置
$$
  O_h=\operatorname{int}\bigcap_{z\in\mathbb R}
                         \{x:\ell_z(x)\ge h(z)\},\qquad
  R_s(h)=e^{isa}H_{h(y/s)}e^{-isa}.
$$
这里 $H_g=b\int g(Y+x)\,\mu(dx)$ 是原始光面位移，$Y=i\partial_k$。存在 $E\mathcal H$ 上实线性的强交换自伴族 $\mathcal A(h)$，使
$$
 \boxed{\begin{gathered}
     e^{it R_s(h)}E\ \longrightarrow\ e^{it\mathcal A(h)}E
                           \quad\text{强收敛，}\quad t\in\mathbb R,\\
      \mathcal A(h)\ge0\quad(h\ge0),\qquad
      \mathcal A(\ell_\bullet(x))=au+bv-ky\quad(x=(u,v,y)),\\
      e^{itD_h}
           =e^{i(1-e^t)\mathcal A(h)}e^{it D_+}
                         \qquad\text{于 }E\mathcal H .
 \end{gathered}}                                                     \tag{1}
$$
$D_h$ 是 $O_h$ 图标准部分的模生成元，与 $D_+$ 用同一单位。该标准部分恰是 $E\mathcal H$。式中未要求各有限 $s$ 时 $E$ 约化 $R_s(h)$。强交换族 $\mathcal A$ 在共同谱上是圆周正测度，对 $F$ 积分，总量为物理能量 $p^0$，一阶空间方向矩为 $\mathbf p$。它与物理平移、$L$ 及 $J_+$ 强交换，后者按实自伴算子理解。正时向 Lorentz 群作用为零锥上的自然换元。

## 外截面的精确几何

存在实常数 $u_0,y_0,v_0$ 及有界光滑余项 $h_0$，使
$$
        h(z)=\ell_z(u_0,v_0,y_0)+h_0(z),
      \qquad \|h_0\|_\infty+\|h_0'\|_\infty+\|h_0''\|_\infty<\infty .
$$
在无穷点用 $1/z$ 展开 $F$ 即得，正负无穷两端用同一 Taylor 式。特别 $O_h$ 夹在两份平移后的完整未来锥之间。其非标准子空间同整锥，因为那两份图的非标准子空间均由同一 $1-E$ 给出，$E$ 约化平移。具体若闭实空间 $H_1\subset H_2$，则 $H_1\cap iH_1\subset H_2\cap iH_2$。实空间复张成稠密来自任一内部小菱形。故 $E$ 正是每个 $O_h$ 的标准投影。

对 $s>\sup h''$ 且 $s>u_0$，记
$$
                  g_s(y)=\sup_{z\in\mathbb R}
                                   (zy-s z^2/2+h(z)).
$$
则
$$
                   O_h\cap\{u<s\}= (s,0,0)+W_{g_s}.                \tag{2}
$$
确实在 $u<s$，右侧按[光面区域的定义](../../20261211-ising-c4-08-even-spectrum/cut.md)要对所有 $\eta$ 有
$v\ge g_s(\eta)-(y-\eta)^2/(2(s-u))$，再取内部。代入上确界，对 $\eta$ 在固定 $z$ 取上确界，结果恰为 $v\ge zy-u z^2/2+h(z)$。因此 (2) 成立。$g_s$ 连续凸且至多二次增长。固定 $h$ 有
$$
 \begin{aligned}
  g_s(y)&=y^2/(2s)+ h(y/s)+\epsilon_s(y),\\
     0&\le\epsilon_s(y)\le C_h s^{-1}\big(1+(y/s)^2\big)
                        \qquad(s\ \text{充分大}).
 \end{aligned}                                                       \tag{3}
$$
下界取 $z=y/s$，上界在该点用 $h''$ 上盖作二次展开后取极值，余量至多 $|h'(y/s)|^2/(2(s-\sup h''))$。$h'$ 有线性上盖，故得所写形式。

## 递增图和纵向酉

令 $K_s^h$ 为 (2) 的模生成元，$K_s=K_s^0$。随 $s$ 递增，区域穷尽 $O_h$，因每枚紧含的菱形最终进入，增广网的代数按有向并生成。故两槽的闭 Tomita 图按递增子空间收敛到整份图。具体用有向并的强星有界逼近取得极限图中的代数向量及伴随，再用闭包即可。由第一图块的连续演算及标准部分不含端点谱，
$$
        e^{itK_s^h}E\longrightarrow e^{itD_h}E
                              \qquad(t\ \text{固定})
$$
强收敛。只须在第一图块谱 $[0,1]$ 两端截去小邻域，内部连续；端点误差以稍大邻域的连续上盖及极限 $E$ 向量无端点质量控制。$h=0$ 同样成立。

由[剖面模群 (1)](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)，取 $\beta=1-e^t$，
$$
 e^{it K_s^h}e^{-it K_s}
       =e^{isa}\exp\big(i\beta H_{g_s-y^2/(2s)}\big)e^{-isa}.
                                                                    \tag{4}
$$
其在 $E\mathcal H$ 上的极限为 $e^{itD_h}e^{-itD_+}$，因为两个强极限都保 $E\mathcal H$。为在 (4) 中去掉误差，先证明
$$
     e^{isa}\exp(i c Q/s^2)e^{-isa}E
                      \longrightarrow e^{2ic a}E,\qquad
                     Q=H_{y^2}=b(Y^2+\kappa).
                                                                    \tag{5}
$$
对抛物线截锥取参数 $t_s$ 使 $1-e^{t_s}=2c/s$，则
$$
       e^{it_s K_s}
              =e^{isa}\exp(i c Q/s^2)e^{it_s B}e^{-isa}.
$$
左侧在 $E\mathcal H$ 上强趋恒等，同一截端点证明适用，因为 $t_s\to0$。另一因子
$e^{isa}e^{it_s B}e^{-isa}
 =e^{is(1-e^{-t_s})a}e^{it_s B}$
强趋 $e^{-2ic a}$。其伴随亦强收敛，且极限保 $E$，故得 (5)。

在每个固定 $E$ 向量上，(5) 的特征函数收敛给相应的 $Q/s^2$ 平移后谱分布紧。$b$ 不随 $s$ 变。由 (3) 和光面共同谱，误差荷的平移后绝对值至多
$$
              C_h s^{-1}\big(b+e^{isa}Qe^{-isa}/s^2\big) .
$$
右端在任一 $E$ 向量上依概率趋于零。各项对固定 $s$ 强交换，故在 (4) 中可以将 $g_s-y^2/(2s)$ 换成 $h(y/s)$，误差在这些向量上按范数趋零。不需要对 $Q/s^2$ 给高阶矩。

## 线性和几何

由 (4) 先在 $\beta<1$ 取得 $e^{i\beta R_s(h)}$ 对 $E$ 向量的强极限，且极限是 $E\mathcal H$ 上的酉。对任意实参数可取若干相同的小步长相乘，故取得强连续酉群。其生成元记作 $\mathcal A(h)$。因原来同一 $s$ 的这些酉强交换且相乘对应相加，极限亦然。正性由正荷的谱分布支撑及特征函数收敛给出。

若 $h(z)=\ell_z(x)$，则 $O_h=x+V_+$。由模协变和 $e^{itD_+}U(x)e^{-itD_+}=U(e^t x)$，(4) 的极限是 $U((1-e^t)x)$。故得平移公式。等价地，$\mathcal A(1)=b$，$\mathcal A(z)=k$，$\mathcal A(z^2)=2a$。其中最后一式也由 (5) 直接得到。在 $|F|\le1$ 时，$\pm\mathcal A(h)\le\mathcal A(t_\bullet)=p^0$。以可数稠密测试、共同谱和 Riesz 表示，可逐谱点得到圆周有限正测度。所有连续 $F$ 均按一致逼近定义极限。取 $F$ 的常数和一次空间坐标给总量和空间一阶矩，后者的号由 $p\cdot x=p^0 x^0-\mathbf p\cdot\mathbf x$ 确定。由正性和 (5)，(1) 第一式也可延至任意连续 $F$。

对 Lorentz 变换 $g$，$gO_h=O_{h\circ g^{-1}}$，这里右侧沿齐次函数读。因 $E$ 及 $D_+$ 与 $g$ 对易，应用 (4) 得 $\mathcal A(h)$ 的 Lorentz 协变。平移强交换也已由荷的共同谱给出。几何伸缩 $e^{irD_{\rm g}}$ 将 $O_h$ 送到 $O_{e^r h}$，故在 $\mathcal A(h)$ 上按 $e^r$ 齐次。另一方面，由 (1) 末式的单参群律，将 $t$ 与 $r$ 的公式相乘，有
$$
          e^{irD_+}\mathcal A(h)e^{-irD_+}=e^r\mathcal A(h)
$$
按酉群理解。故 $\mathcal A(h)$ 与 $L$ 强交换。对 $h\ge0$，还需 $J_+$。下面用代数来核验。

## 代数与共轭

记 $\mathcal B_h$ 为 $E\mathcal M(O_h) E$ 在 $E\mathcal H$ 上的限制。因 $E$ 是同一份真空支撑且属于每个 $\mathcal M(O_h)$，此为标准代数。先证
$$
       e^{i\mathcal A(h)}\mathcal B_0e^{-i\mathcal A(h)}
                                          =\mathcal B_h .           \tag{6}
$$
实际上在原空间，$e^{iR_s(h)}$ 将 $\mathcal M(C_s)$ 送到位于 $u<s$ 的平移剖面区域代数，其剖面为 $y^2/(2s)+h(y/s)$。这一剖面和 $g_s$ 的差只在 (3) 所述的范围内。为免对区域作极限比较，直接取 (4) 右端 $\beta=1$ 的酉 $V_s$，它在原空间将 $\mathcal M(C_s)$ 准确共轭到 $\mathcal M(O_h\cap\{u<s\})$，且在 $E$ 上与伴随分别强趋 $V=e^{i\mathcal A(h)}$ 和 $V^*$。固定 $A\in\mathcal M(C_{s_0})$，对 $s>s_0$ 有 $V_s A V_s^*\in\mathcal M(O_h)$。将两端投 $E$ 后取弱极限得到 $V(EAE)V^*\in\mathcal B_h$，因两边测试经 $V_s^*$ 后强收敛且极限仍在 $E\mathcal H$。按有向并生成即得一个包含。反向取 $A\in\mathcal M(O_h\cap\{u<s_0\})$，改用 $V_s^*$ 同理。此证明不要求有限截锥的真空支撑就是 $E$。

对 $h\ge0$，$O_{t h}\subset O_0$ 于 $t\ge0$。由 (6)，$e^{it\mathcal A(h)}$ 在正时间给保持 $\mathcal B_0$ 的内向共轭，固定真空且生成元非负。标准模平移的 Borchers 关系给
$J_+e^{it\mathcal A(h)}J_+=e^{-it\mathcal A(h)}$，即按实自伴算子与 $J_+$ 交换。一般实 $h$ 可写成两个非负剖面之差。同样可在标准实空间而非代数上应用该关系。这里取应力问题所用的同一半边模平移定理。

## 静止标量的单次读数

在类时部分，给定动量 $p$ 沿标准推进回静止系。将圆周的测度用一次齐次换元搬到静止系再除以 $M$，得到总质量为一、前两个空间坐标平均都为零的交换正算子值概率。它在静止自旋零上的压缩是均匀圆周概率乘恒等。确实协变性使该压缩旋转不变，唯一的归一旋转不变标量测度为 Haar 概率，再作极化即可。逐纤维使用这一论证时，可在紧动量片上先把测试搬到静止系，以可数连续函数组取共同代表；推进协变给所得算子场在所选标架中与外动量无关，静止转动协变由小群给出。等价地可在适配 $b,k$ 表示中先消去零旋转和平移参数，见[内部标架](../global/angle.md#内部表示)。

在静止系 $b=M/\sqrt2,k=0$。令 $y=z/\sqrt2$，用 $h(z)=g(y)$，先取紧支 $g$。角为 $\theta=2\arctan y$，且 $t_z=(1+y^2)/\sqrt2$。因此
$$
   \boxed{\quad
      \Pi_0\,\mathcal A(g(\bullet/\sqrt2))\,\Pi_0
            = b\int_{\mathbb R}g(y)\frac{2}{\pi(1+y^2)^2}\,dy\ \Pi_0
                         \quad\text{于静止系}.}                    \tag{7}
$$
$\Pi_0$ 为标准部分的静止自旋零投影。此处只确定一次测量。它不使整份概率核在每个共同谱点都等于该密度，也未说明有限截面的原始光面读数同样有这个形式。

## 适用边界

若 $E$ 只含真空，以上结论可能仅为平凡表示。若 $K_*<\infty$，则全部迹列在 $E$ 内，因此 (7) 对迹列及其 $L$ 谱窗非平凡。若另知[迹乘积子空间](../orbit/subspace.md)在 $E$ 中，它也约化上述无穷远能流，由有限 $s$ 的约化和 (1) 得出。这里未证明非标准部分为零，也没有从 (7) 得出 $L$ 在迹列上为零。
