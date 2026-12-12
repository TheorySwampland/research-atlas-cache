# 用一枚固定的正质量迹波检测远条带

**ising-c4-05 子研究，Lacia 的条件证明。** 本页接[穿孔窄条 (1)、(5)–(6)](puncture.md)、[两端分解 (3)–(7)](endpoint.md)及其输入。新用 t13t 的[双磁波 (2)](../../20261211-conformal-locality/shellflux/pair.md)、[光向剖面 (1)–(3)](../../20261211-conformal-locality/shellflux/profile.md)、[逆迹配对 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)、[两纵坐标 (1)](../../20261211-conformal-locality/shellflux/shift.md)，07 的[实推进](../../20261211-ising-c4-07-radial-comparison/orbit/angle.md#紧能带上的实推进)。这些均保持候选状态。与前稿的区别是先固定一枚紧谱向量，再作任意大推进。所需的依赖性仅涉及**固定正质量紧段**，不需把极小或极大质量带加在一起。

## 结论

取同一条实际切线。坐标和推进方向用主端[大推进 (1)–(2)](../boost/limit.md)。实时间为 $s$，面内纵坐标为 $x$，横坐标为 $y$，即此前的第二、第一坐标。$u=(s-x)/\sqrt2,\ v=(s+x)/\sqrt2$，平移相位
$$
        Es-px-ky=au+bv-ky,\qquad
        a=\frac{M^2+k^2}{2b},\quad A=E=(a+b)/\sqrt2 .
$$
这里 $M$ 表内部质量，真面二次标记仍在 $d\mu$ 中。$B_\epsilon$ 使点坐标变为 $(\epsilon u,\epsilon^{-1}v,y)$，$0<\epsilon<1$。取一枚固定的标量迹槽波 $\Phi$，在
$$
        \mathscr H=L^2\left(\frac{db}{4\pi b}\frac{dk}{2\pi};\mathcal K\right)
$$
中由 $J_\ell$ 嵌入。可取 $(b,k,M)$ 的光滑紧支输入，支在 $b,M>0$。$\mathcal K$ 是光面的内部空间，$J_\ell$ 槽取欧氏正号 $M^{-2}\Theta$，同 t13t 逆迹配对稿。置
$$
           h_\epsilon=\sqrt{2\epsilon}\,e^{\epsilon A}B_\epsilon^*\Phi,
      \qquad
           \|D h_\epsilon\|_{\mathscr E}\le C_\Phi .
$$
此界由 $B_\epsilon A B_\epsilon^*=(b/\epsilon+\epsilon a)/\sqrt2$ 即得。

令横区间 $I_-<I_+$ 有正距，$J_\pm$ 是各自稍大的开邻域，闭包仍有正距。定义
$$
       O_\pm(\epsilon)=\{|x|<\epsilon^{\gamma_0},\ y\in I_\pm\},
   \qquad T_\pm(\epsilon)=\{|x|<\epsilon^{\gamma},\ y\in J_\pm\}.
$$
用 $\mathcal V_{T}(D h;O)$ 表[前稿 (1)](puncture.md)的半范数，给定 $T$ 以外的全部真实面记录，标记点限在 $O$，这次 $T$ 不依赖标记点。若 $\Lambda_a$ 在内段非零，则存在固定区间和**同一枚** $\Phi$，使
$$
 \boxed{\quad
    \mathcal V_{T_\mp(\epsilon)}(D h_\epsilon; O_\pm(\epsilon))
        \ge \frac{c_*}{\epsilon g(\epsilon)^2}
        \ge c_*'\epsilon^{\,2\beta-1}
                     \qquad(0<\epsilon<\epsilon_*) .\quad}          \tag{1}
$$
这里 $0<\gamma<1,\ 0<\gamma_0<2-2\beta$ 任取，常数可依赖这两个数。$g(\epsilon)^2$ 是当前切线的径向磁二点。首个下盖与 03 [点标记 (2)](../../20261211-ising-c4-03-even-channel/mark.md)中的 Hellinger 亲和度平方同阶。若对每条切线、每枚这样的固定紧谱波及几何，至少有一端在某组允许幂及某列 $\epsilon\downarrow0$ 上达 $o(1/(\epsilon g(\epsilon)^2))$，则按 t13t [选择稿 (1)](../../20261211-conformal-locality/light/selection.md)及其余输入，得完整 Comparator C。

## 两端磁窗和紧谱极限

取 $y\in I_-,z\in I_+$，$\eta(y,z)$ 光滑紧支，纵向测试 $f_-,f_+$ 先取实光滑紧支，令 $t=\epsilon$，定义真面读数
$$
  G_t=t^{3/2}\int
    \eta(y,z) f_-(r)f_+(l)
          \xi(\sqrt2 t r,y)\xi(\sqrt2 t l,z)\,dr\,dl\,dy\,dz .       \tag{2}
$$
磁点只在积分下使用。记 $d\omega=\eta(y,z) f_-(r)f_+(l)\,dr\,dl\,dy\,dz$，下标 $\eta'$ 表以 $\eta'$ 代 $\eta$。$\widehat f(q)=\int e^{iqr} f(r)dr$。记
$$
           w_-=\frac{z-Y}{z-y},\qquad
           w_+=\frac{Y-y}{z-y},\qquad Y=i\partial_k ,
$$
后两项在双磁波上按 t13t 光向剖面稿作核运算。以 $\zeta_{y,z}$ 表双磁波去掉共同纵向坐标后的核。定义
$$
 \begin{aligned}
     \mathcal B_{\eta}(b)&=\iint \eta(y,z)
       \widehat f_-(b w_-)\widehat f_+(b w_+)\zeta_{y,z}\,dy\,dz,\\
     \mathfrak B[\eta]&=\langle\Phi,b\mathcal B_\eta\rangle .
 \end{aligned}                                                      \tag{3}
$$
$\mathfrak B[w_\pm\eta]$ 表在核中再乘相应的 $w_\pm$。内积对第二槽线性。$b$ 在正紧段，在每一 $2\beta-1<s_0<1/2$ 的负阶空间 $\mathcal H_*^{-s_0}$ 上，(3) 的核运算由一个有界剖面 $G$ 及 $1-G$ 的光滑演算给出。取 $G$ 在左端读零、右端读一，作用在核上正是 $w_+$。可直接将两函数用 Fourier 积分展开，按光向剖面稿 (3) 前的多项式群界积分。$Y\mathcal B$ 的同类解释由质心式给出。

对限在 $b$ 正紧段的任一固定紧能带谱投影 $P$，
$$
                   t^{-3/2}P B_t G_t\ \longrightarrow\
                                  P\mathcal B_\eta .                \tag{4}
$$
这里 $B_t$ 仍是实推进而非单点磁梯度。只需 $P$ 进一步限在 $b$ 的正紧段，以下均如此取。确实 $B_t$ 把 (2) 的两点移至 $(-t^2 r,r,y),(-t^2 l,l,z)$，三元组依次为两个光向坐标和横位置。它们在紧参数内始终严格类空。由 t13t [紧能带类空点光滑性](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)，锐时乘积在该带上的核就是实时间磁点乘积，且有一致的连续极限。该稿用 $u$ 作外变量，这里将两个光向互换。再用其零旋转及平移式，极限的相位正是 $e^{ib(r w_-+l w_+)}$。积分得 (4)。乘 $P$ 后无需对未截断双磁波要求普通空间二次范数。

## 在真面梯度中分别读出

设 $Y_t(r,y)=X(\sqrt2 t r,y,t)$，$Z_t(l,z)=X(\sqrt2 t l,z,t)$ 为两枚欧氏点，$u_Y,u_Z$ 为真面预测。定义
$$
   U_- = t^{3/2}\int (Du_Y)u_Z\,d\omega ,\qquad
   U_+ = t^{3/2}\int u_Y (Du_Z)\,d\omega .
$$
有
$$
       \boxed{\qquad
       t^{-1}\langle D h_t,U_\pm\rangle_{\mathscr E}
                         \ \longrightarrow\ \mathfrak B[w_\pm\eta].
       \qquad}                                                      \tag{5}
$$

先求和。由两端稿 (5) 后的条件协方差梯度估计，
$$
        \|D P_t G_t-U_- -U_+\|_{\mathscr E}
                              \le C t^{3-\beta}=o(t).
$$
故和的极限是 $t^{-1}\langle h_t,A P_tG_t\rangle$ 的极限。用 (4) 并把 $A$ 作用到第一槽，真空项消失，所得恰为 (3)。在此步 $e^{tA}$ 被 $P_t$ 抵消。

再求差。记 $F(s_1,s_2)$ 为两枚磁点分别取欧氏高度 $s_1,s_2$ 的乘积给定真面的预测，$F=F(t,t)$，$D_-^{\,t}=\partial_{s_1}-\partial_{s_2}$。两端稿的截断乘积差和 (4) 式导数误差给
$$
     \langle D h_t,U_--U_+\rangle
         =-t^{3/2}\int\langle h_t,D_-^{\,t}F\rangle\,d\omega+o(t).
$$
确实误差至多 $C_\delta t^{3/2}\|h_t\|_2 t^{2-\delta-2\beta}$，$\|h_t\|_2=O(\sqrt t)$。取横位置刚体算子 $L_y$，不用作纵向实推进。它在两点上的作用为
$$
      L_y F=-y\,\partial_{s_1}F-z\,\partial_{s_2}F+
                                t(\partial_y+\partial_z)F ,
$$
故 $-(z-y)D_-^{\,t} F=(y+z)A F-2L_y F+2t(\partial_y+\partial_z)F$。最后一项把导数移到测试，除以 $t$ 后由 (4) 及 $\|h_t\|=O(\sqrt t)$ 可忽略。$L_y$ 的作用可用[刚体式](frame.md#仿射位移给出一阶导数)及小角虚推进的 OS 实现。具体在两磁点的清洁壳中先取欧氏小角搬运，真面向量的导数由分离核给出，故它在自伴推进生成元的域，作用正是上述负角导数。也可在两个正高度先用光滑磁窗逼近，在旋转区间内保留固定正高度，由[小角公式](../../20261211-ising-c4-07-radial-comparison/orbit/angle.md#紧能带上的实推进)及闭性传递。因而可移到第一槽。无需 $U_\pm$ 在标记位置乘子的域内。

在标量迹槽，$L_y=i E\partial_k$，微分保持 $p,M$ 不动。这由标量推进或对 $e^{-sE-iky}$ 的点波直接验号。固定 $p$ 时 $\partial_k b=k/(\sqrt2 E)$。因此将 $L_y h_t$ 送回固定紧带并消去时间因子后，
$$
  \frac{\sqrt2\, t}{\sqrt{2t}}\,
      B_t P_t L_y h_t
     =(b+t^2 a)Y\Phi + i t^2 k\,\partial_b\Phi
                                      +i\sqrt2\,t^2 k\,\Phi .
$$
这只是谱坐标换元，全部项在同一紧能带内。换 $L_y$ 为 $A$ 得 $(b+t^2 a)\Phi$。由 (4) 得差的极限是
$$
   \mathfrak B[(y+z)\eta/(z-y)]
       -2\langle Y\Phi,b\,\mathcal B_{\eta/(z-y)}\rangle
                =\mathfrak B[(w_--w_+)\eta].
$$
移 $Y$ 用光向剖面稿的质心式及 $Y$ 与剖面强交换。证 (5)。

## 选出一枚固定波

若内段缺陷非零，在非零点取三个小互隔横区间。按实解析密度，取 $\eta$ 为非负实乘积窗，另取非负实横窗 $F(Y)$ 支在中央，使缺陷对 $F(Y)\eta(y,z) w_\pm$ 均有同号非零读数。这里 $Y=y+\ell$。在两个窗口内取 $w_\pm$ 时其值都在 $(0,1)$ 的一个紧段上。

先用 t13t [逆迹配对 (1)–(4)](../../20261211-conformal-locality/shellflux/bridge.md)中的 $F(Y)S_e$，外乘非负非零光滑正紧带窗 $\lambda(b)$，$S_e=J_\ell[H(eM)]$。在该核配对中可使 $\widehat f_\pm$ 在全部所需 $b w_\pm$ 邻域恒一、实偶光滑紧支且避开零。故 (5) 右侧的纵向因子在中央测试上正好被删除，$b$ 积分给固定正常数。$w_\pm$ 先拆成一次 $Y$ 与 $y,z$ 光滑系数，分别使用逆迹配对，故 $e\downarrow0$ 时两份极限都非零。固定一个足够小的 $e>0$。

按 $\mathcal H_*^{s_0}$ 逼近第一槽。先将 $k$ 截到大紧段，继而把质量限制在远离零的正紧段，用光滑截断。由于 $S_e$ 具有任意质量图阶，$F$ 光滑，且迹质量无零原子，这些截断误差趋零。由 (3) 的负阶上盖可固定一枚这样得到的 $\Phi$ 使两份配对仍非零。前项全消矩的 $f_\pm$ 是 Schwartz 窗。对任意预定有限 $L$，可再将它们用实光滑紧支窗逼近，同时使
$$
               \int s^j f_\pm(s)\,ds=0,\qquad 0\le j\le L .         \tag{6}
$$
先乘扩大截断，再用 $L+1$ 份固定紧窗作趋零的矩校正，这些窗可取不同点的窄平移使矩阵可逆。按 (3) 的指数群上界，逼近不改两份非零性。故可在固定 $\Phi$ 下按 $\gamma$ 选择所需 $L$。这里没有用非零紧支函数消去全部矩。

## 穿孔和位置定位

只写左端，取 $\eta=\eta_-\otimes\eta_+$。记
$$
        V_-(y,x)=\eta_-(y)f_-(x/(\sqrt2 t)),\qquad
        V_+(z,x)=\eta_+(z)f_+(x/(\sqrt2 t)),\qquad
        v_\pm=P_t\xi(V_\pm).
$$
两个水平位置的次序在测试中按所示换回。由 (2) 的 Jacobian，
$$
         U_-=\tfrac12 t^{-1/2} (D v_-)v_+,\qquad
         \|v_+\|_p\le C_p t^{3/2}g(t)\quad(p<\infty).
$$
第二式是[窄条稿 (5)](strip.md)的 Wick 矩版本，原来的面磁窗也有同一上盖。固定条内一点，距它小于 $t$ 的二点积分用 $g(s)\le C g(t)(t/s)^\beta$，较远段用 $g(s)\le C g(t)(t/s)^\alpha$。因 $2\beta<2,2\alpha>1$，两段合计至多 $C t^2 g(t)^2$，再乘面积 $O(t)$ 即得。以下 $P$ 表略大于左端的一枚固定有界矩形，内含 $\{|x|\le1,\ y\in I_-\}$，并与 $J_+$ 留正距。先用[两端稿 (7)](endpoint.md)的远端两矩及 Hölder 插值，对 $D v_-$ 在 $P^c$ 的部分逐点使用后乘 $V_-$ 的一次范数 $O(t)$，得
$$
   \|{\bf1}_{P^c}U_-\|_{\mathscr E}
                      \le C_\delta t^{7/2-2\beta-\delta}.
$$
对于 $P$ 上的标记，沿用穿孔窄条稿的 $W_l$ 磁振幅提升。记 $R_l$ 是该稿 (6) 证明中的非负一阶偏移积分，但这次被积式多乘 $|V_-|$。由该处相同的单环上盖，面窗的二次范数为 $O(\sqrt t)$，故
$$
         \limsup_l\|R_l\|_2\le C t^{2} g(t).
$$
无位移的版本上盖为 $C t g(t)$，直接用 $R_l$ 含 $t$ 倍无位移项。两者在积分平方的二次范数中仍有固定多项式上盖。与 $t^{-1/2}v_+$ 同乘后用任意高矩和插值，得
$$
  \limsup_l\|t^{-1/2} v_+ R_l\|_2
                              \le C_\delta t^{3-2\beta-\delta}.     \tag{7}
$$
无位移的**精确**二次范数上盖不必损失 $\delta$。由 $U_-$ 和 $U_+$ 在对方片外的上式远端界、两端和的 $o(t)$ 余项，及
$$
      \|D P_t G_t\|_{\mathscr E}\le C t^{-1/2}\|G_t\|_2
                                      \le C t^2 g(t)^2
$$
即得 $\|U_-\|_{\mathscr E}\le C t^2 g(t)^2$。这里 $\|G_t\|$ 用两窄条的四次矩与 Jacobian，不需独立性。所丢的 $o(t)$ 项可吸收，因为 $t g(t)^2\to\infty$。

在 $P\setminus O_-(t)$，左窗点离标记至少常数倍 $t^{\gamma_0}$，由 (7) 及标记极限，
$$
     \|{\bf1}_{P\setminus O_-(t)} U_-\|_{\mathscr E}
                          \le C_\delta t^{3-2\beta-\delta-\gamma_0}
                          =o(t)
$$
取 $\delta>0$ 充分小。于 $O_-(t)$，$U_-$ 的提升取 $\frac12 t^{-1/2} v_+ W_l v_-$。按[穿孔窄条 (5)](puncture.md)将左端每个单磁点的协方差换成只读左端固定稍大底片的条件平均，由 (7) 误差的二次范数上极限为 $o(t)$。现在向 $T_+(t)$ 以外资料投影时，左因子不动，右因子 $v_+$ 变成相应单点给定条带外资料的积分。按[穿孔窄条 (9)](puncture.md)的一维 Taylor 证明，用 (6) 得其上确界至多
$$
        C_L t\,(t^\gamma)^{-\beta}(t^{1-\gamma})^{L+1}.
$$
因此预先取 $L$ 足够大，整个提升在给定右条带外资料后的二次范数上极限为 $o(t)$。这里没有使用给定资料和标记的独立性。

按穿孔窄条稿 (3) 及末段的延拓，最后得到
$$
 |\langle D h_t,U_-\rangle|
   \le o(t)\|D h_t\|_{\mathscr E}
         + C t^2 g(t)^2\mathcal V_{T_+(t)}(D h_t;O_-(t)).
$$
式 (5) 及固定波的非零性给出 (1)，另一端同理。

**现状。** 主端大推进式已控制这些梯度的标记位置弱极限。即使知道全部位置分布，也不立即控制给定远窄条以外资料后的振幅。这里仍缺 (1) 量级上的条件波动上盖，未由位置弱收敛断言之。
