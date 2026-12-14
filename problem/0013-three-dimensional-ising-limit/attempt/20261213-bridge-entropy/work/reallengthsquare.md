# 对数长度的对称窗与二次观测

## 1　为什么再改一次窗

沿用[动窗稿](reallengthflow.md)的记号和候选前提，加用[质量相位第 2 节](currenttransport.md)的内部质量型共轭和交换子。仍对每一实际切线，常数对切线一致。以下是纸面候选。

**定理。** 动窗稿 (2) 的范围可扩大为 $0<\alpha<1/2$，(1) 相应扩大为 $0<\gamma<1/2-\delta_+$。还有对每个 $0<\beta<1/2-2\delta_+$ 一致的二次式
$$
   \boxed{\quad
     q_{\sqrt{k/n}}(Y)^2
       B_k(\sigma_{\frac12\log(k/n)}Y)^2
               \le B_n(Y)^2+C_\beta n^{-\beta},
                         \qquad k\ge n\gg1 .\quad}                   \tag{1}
$$
这里严格用到 $\delta_+<1/4$。前稿 $1/3$ 的误差阶在只知 $\delta_+<1/4$ 时还不够推 (1)。改进来自在对数长度上取对称核，利用**固定长度**的导数再消掉一次窗速度。

## 2　多取一次固定长度导数

以下 $y=\log(\Lambda/s)$，撇号改为对 $y$ 求导，$P_s(f)$ 简记 $P_s(m\mapsto f(\log m))$。仅用 $y$ 的固定紧段，$R=R_s$，$V=\dot R_s$、$W=\ddot R_s$ 均指固定 $\Lambda$ 的对数时间微分。记 $\chi$ 在测试窗邻域为一，支于稍大紧段。由动窗稿 (3)–(5)，$R,V,W$ 在固定紧段范数一致有界，而在长度为 $\ell\ge s^{-1/2}$ 的小 $y$ 窗 $I$ 上
$$
 \|\mathbf1_I R\|\le C\sqrt\ell,\qquad
 \|\mathbf1_I V\|+\|\mathbf1_I W\|\le C_\epsilon\ell^{1/2-\epsilon}. \tag{2}
$$
第二阶也用动窗稿 (5) 的插值，$j$ 阶余项给 $O(\sqrt\ell/h^2+h^{j-2})$，取 $j>1/\epsilon$ 即可。

另有
$$
                          s\|M\chi V\|^2\le C.                       \tag{3}
$$
确实，记 $\mathcal C=i[H,Q]$，在局部图对偶中有
$$
         V=-sHR/2-i\mathcal C R/4,\qquad
         W=-sH(V+R)/2-i\mathcal C V/4 .
$$
第一式将 $e^{Q/(2s)}$ 移过 $H$，二次项与指数导数抵消。局部合法性可将 $Q$ 在测试支撑稍外改成光滑平尾，按相位共轭的双交换式在有界乘子上扩到实指数，局域性使截断处无贡献。第二式固定长度微分，$w_s$ 在质量图内可微到任意阶，固定紧长度段的指数及导数都是有界图乘子。以 $\chi^2 V$ 测第二式实部。$\mathcal C$ 项只剩 $[\chi^2,\mathcal C]=4i(\chi^2)'$，为有界项。由乘子平方公式，$s\Re H(\chi^2 V,V)=s\|M\chi V\|^2+O(s^{-1})$。交叉项在 $R$ 一槽可插入稍大截断 $\chi_1$，由动窗稿 (3) 有 $\sqrt s\|M\chi_1 R\|\le C$。而 $\sqrt s\|M\chi^2 V\|\le C(1+\sqrt s\|M\chi V\|)$，由两窗分割。吸收即得 (3)。

令
$$
  T(f)=2\Re\langle fR,V\rangle,\qquad
  S_f(U_1,U_2)=s\,\Re H(\chi U_1,fU_2).
$$
由[单轨谱稿 (7)](reallength.md) 和一次固定长度微分，
$$
 \begin{split}
 P_s(f')&= T(f)+S_f(R,R),\\
 T(f')&=2\Re\langle fR,W\rangle+2\langle V,fV\rangle
           +S_f(R,R)+S_f(V,R)+S_f(R,V).
 \end{split}                                                        \tag{4}
$$
第二行微分时同时冻结 $f$ 和 $\chi$ 的物理长度位置。第一行在附近每个时刻都可对这两个固定长度乘子使用，$f'$ 就是固定的 $\Lambda\partial_\Lambda f$。因而不再出现动窗导数。

## 3　对称移动窗

仍在 $s=t e^v,\ 0\le v\le v_*=\log(u/t)\le\log 2$。固定 $x\in J\Subset(0,\infty)$，取 $L=C_J\sqrt{\log t}$，常数充分大。令 $\theta$ 为前稿的截断，另取偶且正半轴非增。令
$$
 \begin{split}
 F(z)&=x\sqrt{2/\pi}\, e^{-2x^2 z^2}\theta(z/L)^2,
       &K(z)&=\int_z^\infty wF(w)\,dw,\\
 r&=\min\{s^{-1/2}+(c/L)\min(v,v_*-v),\ t^{-1/4}\},
       &z&=(y-\log x)/r,\\
 f&=r^{-1}F(z), &g&=\dot r\, z f,\qquad h=K(z).
 \end{split}
$$
由偶性，$K$ 非负、紧支，且 $K\le C_J F$，后者在正半轴将截断提到积分外即得。$K$ 的二阶导数一致有界。$c>0$ 足够小，$A=f+g\ge f/2$，而
$$
                       \dot f=-g',\qquad g=-\dot r\, h'.
$$
前者在固定 $y$ 下，后者是对称性产生的紧支原函数。

记 $\mathcal E=s\|M\sqrt A\,R\|^2$。与动窗稿 (6) 同算，因现在窗在 $y$ 上移动，少一项 Jacobian，
$$
 \frac{d}{dv}P_s(f)
        =-\mathcal E+s^{-1}P_s(e^{-2y}|(\sqrt A)'|^2)
                            +\dot r\, T(h').                       \tag{5}
$$
第二项为 $O(1/(sr^2))$，由动窗稿 (4) 和分段的 Gaussian 衰减即得。以下将 (4) 的第二行用于 $h$。

先证明
$$
 \begin{split}
   |S_h(R,R)|&\le C(r\mathcal E+L/(sr)),\\
   |S_h(V,R)+S_h(R,V)|&\le
       C\sqrt{r\mathcal E+L/(sr)}+C_\epsilon (Lr)^{1-\epsilon}/(sr^2).
 \end{split}                                                        \tag{6}
$$
对于非负光滑乘子 $b$ 形式上有
$$
       S_b(U,U)=s\|M\sqrt b\,U\|^2
                  -s^{-1}\langle U,e^{-2y}|(\sqrt b)'|^2 U\rangle .
$$
若 $b$ 支于 $|y-\log x|\le2Lr$，且 $\|b\|_\infty+r^2\|b''\|_\infty\le C$，则可换成 $b_\eta=(\sqrt{b+\eta}-\sqrt\eta)^2$，其平方根光滑，导数为 $O(1/r)$，因为 $|b'|^2\le2\|b''\|_\infty b$。$b_\eta\to b$ 于 $C^1$，左边因图乘子估计收敛。以下若平方根未必光滑，先对该近似计算再取上界的极限。

对 $b=h$ 和 $b=C_1 r A-h\ge0$ 分别应用，二者均满足上述一致界。由 (2) 得 $S_b(R,R)\ge-CL/(sr)$，又 $S_A(R,R)\le\mathcal E$，证第一行。对 $b=h_\eta$ 极化平方公式，主项为 $2s\Re H(\sqrt b V,\sqrt b R)$，由刚证的第一行和平方公式，
$$
 \limsup_{\eta\downarrow0}s\|M\sqrt b R\|^2\le C(r\mathcal E+L/(sr)).
$$
另一槽 $s\|M\sqrt b V\|^2\le C$，只须对 $\chi V$ 用两窗分割、(3) 及 $1/(sr^2)\le1$。交叉乘子误差用 (2) 得 $C_\epsilon(Lr)^{1-\epsilon}/(sr^2)$。这证明 (6)。

将 (6) 代回 (4)。因 $r\ge s^{-1/2}$，$L/(sr)\le Lr$，(2) 还给出
$$
 |T(h')|\le C_\epsilon (Lr)^{1-2\epsilon}
                      +C r\mathcal E+C\sqrt{r\mathcal E+L/(sr)} .
$$
式 (5) 中 $C|\dot r|r\mathcal E$ 可吸收至 $\mathcal E/4$。$C|\dot r|\sqrt{r\mathcal E}$ 至多 $\mathcal E/4+C|\dot r|^2 r$。最后，
$$
 \begin{split}
 \int_0^{v_*}\frac{dv}{sr^2}&\le C(1+L)t^{-1/2},\\
 \int_0^{v_*}|\dot r|\sqrt{L/(sr)}\,dv&\le C\sqrt L\, t^{-1/2}t^{-1/8},\\
 \int_0^{v_*}|\dot r|(Lr)^{1-2\epsilon}\,dv
                    &\le C_\epsilon L\,t^{-1/2+\epsilon/2}.
 \end{split}
$$
第一行同动窗稿平台估计，另两行按 $r$ 的增减两段积分。故对每个 $\alpha<1/2$，
$$
             P_u(f_u)-P_t(f_t)\le
                   -\tfrac12\int_0^{v_*}\mathcal E\,dv+C_{\alpha,J}t^{-\alpha}.
$$
在两端，$P_s(f_s)=xD_X(s,x)+O_J(t^{-1/2})$。只要在动窗稿第 4 节的 Stirling 展开取 $m=x e^{z/\sqrt s}$，主指数即 $-2x^2 z^2$，余项仍为 $O_J((1+|z|^3)/\sqrt s)$，窗外按同一 Gaussian 上界估计。

## 4　回到实际伸缩

照动窗稿第 4 节按二倍段求和，得到本页所述两项指数改进。由动窗稿 (4) 及单矩的 Gaussian 上界，$D_X(t,x)\le C_J$。取 $x=1/\sqrt2,\ t=2n$ 且 $X=\sigma_{-\frac12\log n}Y$，即得 $B_n(Y)\le Cn^{\delta_+}$。因两边均非负，将改进后的动窗稿 (1) 平方，选取 $\gamma=\beta+\delta_+$ 即证 (1)。

此处二次观测仍与单矩同步变阶。没有从平方后的正变差估计推断固定观测的伸缩导数消失。
