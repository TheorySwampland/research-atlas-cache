# 宏观两半空间在一阶域上的真空对齐

Lacia。采用 03 [单向远楔 (1)–(4)][half]、[两份宏观作用 (1)–(4)][image]、[两侧映射 (1) 前后][same]及本端[两楔配对 (3)](wedge.md)的候选前提。固定题定模型实际磁切线列，$\mathcal T=P\mathcal T_n$，$A=a-a_0,\ D=Q-Q_0$ 为[两份余量 (1)](residual.md)。给定 $R_i\to_\omega\infty$，在 $(u',v',y')=(u,v_{\rm lab}/R_i^2,y/R_i)$ 单位下的宏观极限网记为 $Y$。下文省略宏观坐标的撇号，$b_Y$ 平移 $v$，$a_Y$ 平移 $u$。只在 $Y$ 的真空空间上用标准实空间和模算子。

## 断言

设 $z\in\mathcal T\cap\ker A$ 为单位向量。取一枚非零、非负、光滑紧支、支撑不交零的 $g$。置
$$
       V_t=e^{it H^Y_{n,g}},\qquad U_t=e^{itF},\qquad
       e^{itF}=\big[e^{itH_{n,R_i^2 g(\cdot/R_i)}}\big]|_\mathcal T .
$$
按 03 宏观稿 (4)，$0\le F\le C_g D$，且二者强对易。若
$$
                       z\in\operatorname{Dom}F ,
$$
特别若 $z\in\operatorname{Dom}D$，则有
$$
  \boxed{\quad
      J_+=J_-,\qquad J_\pm(C\Omega_Y)=\tau_\pm(C)z
       \quad(C\text{ 在 }v\gtrless0\text{ 一侧}).
     \quad}                                                          \tag{1}
$$
两边映射的定义先分别用各自一侧，等式是在整个 $\mathcal H_Y$ 上。条件从 03 的 $Fz=0$ 放到有限一阶图。没有在此断言 $F$ 也交织，或把这个域换成半阶域。结论自动延至 $\ker A$ 内满足条件向量的线性张成闭包。

## 压缩乘子

按 03 两侧稿，$Az=0$ 使两份映射都是等距，分别交织 $a_Y$ 与 $A$。令 $K=J_-^*J_+$。它是收缩，固定真空且与 $a_Y$ 强对易。在右楔 $W_+=\{u<0<v\}$ 的实空间 $K$ 保持实性。事实上对楔 $W_-=-W_+$ 中自伴元 $B$ 及 $W_+$ 中自伴元 $C$，$\tau_-(B),\tau_+(C)$ 交换，故 $\langle B\Omega_Y,K C\Omega_Y\rangle$ 实。先用紧含局域元，再按 03 宏观稿的两侧正规性延拓。用实际楔对偶得所称实性。

令 $\Delta$ 是右楔的真空模算子，纵推进 $\mathcal U_s=\Delta^{-is/(2\pi)}$ 使
$\mathcal U_s a_Y\mathcal U_s^*=e^{-s}a_Y$。记
$$
        K_s=\mathcal U_s K\mathcal U_s^*,\qquad s\in\mathbb R .
$$
$K_s$ 有宽 $\pi$ 的上条带解析收缩延拓。具体地，右实空间的保持给 $S K=K S$ 于 Tomita 域，故 $\Delta^{1/2}K\Delta^{-1/2}$ 延为 $J_W K J_W$，$J_W$ 为楔模共轭。在两槽先用模生成元紧谱，三线给所需的延拓与收缩界，稠密性去截断。于是每个固定 $h$ 有
$$
        \boxed{\quad
           \Re\langle h,(1-K_{s+i\pi/2})h\rangle
             \ge e^{-|s|}\Re\langle h,(1-K_{i\pi/2})h\rangle .
             \quad}                                                \tag{2}
$$
这是非负调和函数沿中线的 Harnack 界，映射 $s\mapsto e^s$ 后两个点在同一虚半轴。用标量条带已足够，不需逐 $a_Y$ 纤维选解析版本。

## 对称小盒

选一枚严格右楔内小菱形 $O$ 和一个常数 $c>0$，使
$$
          O+c e_u\ \subset\ W_g',\qquad
          j_W O+c e_u\ \subset\ W_- .
$$
$j_W$ 为将 $u,v$ 同时反号的几何反射，$W_g'$ 是变形右楔的对楔，使用 03 两侧稿的内含条件。具体取 $g(y_0)>0$ 和小的 $h>0$。右侧小盒中心 $(-h,v_0,y_0)$，取 $c=2h$，使
$$
          0<v_0<\inf_y\left(g(y)+\frac{(y-y_0)^2}{2h}\right).
$$
反射后再移的中心有 $u=3h,\ v=-v_0$。所有包含都可留严格余量。另有 $W_-\subset W_g'$。

取 $C=C^*$ 在 $O$，$B=J_W C J_W$。先用可在稍大内菱形作共同提升的测试即可。把两者同移 $c e_u$ 得 $C',B'$，再用 $\operatorname{Ad}\mathcal U_{\log t}$ 得 $C_t,B_t$，$0<t<1$。则 $C_t$ 在 $v>0$ 且在变形对楔 $W_{tg}'$ 内，$B_t$ 在普通左楔。由共同平移、推进协变及 03 两侧稿的严格内含换腿，
$$
 \begin{aligned}
      X_t&=\tau_-(B_t)\tau_+(C_t),\\
      U_t^* X_t U_t&=\tau_-(Z_t),\\
      Z_t&=V_t^* B_t C_t V_t
          =\mathcal U_{\log t} Z_1\mathcal U_{\log t}^*,
                  \qquad Z_1=V_1^*B'C' V_1\in M_Y(W_-) .
 \end{aligned}                                                       \tag{3}
$$
第一份乘子用左楔上的负半侧包含。第二份由 $C_t$ 所在的公共小菱形用两侧稿中 $e^{-itF}\tau_+(C_t)e^{itF}=\tau_-(V_t^*C_t V_t)$，此算子式不用 $Fz=0$。每次 $t$ 固定后才在原网传递，不要求支撑随 $t\downarrow0$ 一致有界。

## 一阶相消

在 $\mathcal H_Y$ 中 $\mathcal U_{\log t}$ 弱趋真空投影。确实非真空正质量上它沿 $\log a_Y$ 作平移，非真空零射线已由上游排除。由 $J_-$ 等距，(3) 给
$$
      \tau_-(Z_t)z\rightharpoonup m z,\qquad
      \tau_-(Z_t)^*z\rightharpoonup\bar m z,\qquad
                m=\langle\Omega_Y,B C\Omega_Y\rangle .
$$
另一方面 $U_t^*z=z-itFz+o(t)$。把两边的槽同时展开，因 $\langle z,Fz\rangle$ 实，两条一次项的极限恰好相消。因此
$$
   \langle z,X_t z\rangle
      =\langle U_t^*z,\tau_-(Z_t)U_t^*z\rangle
      =m+o(t).                                                       \tag{4}
$$
这里没有用两次 Cauchy 将代价退回 $O(\sqrt t)$。

按 $J_\pm$ 的交织性撤去共同 $u$ 平移，左端即
$\langle J_W C\Omega_Y, K_{-\log t} C\Omega_Y\rangle$。因 $J_W C\Omega_Y=\Delta^{1/2}C\Omega_Y$，移四分之一模幂，得到
$$
     \Re\langle h,(1-K_{-\log t+i\pi/2})h\rangle=o(t),
                            \qquad h=\Delta^{1/4} C\Omega_Y .
$$
由 (2)，$K_{i\pi/2}h=h$。这批 $h$ 的复张成稠密。确实取严格更小的盒，盒内元纵推进小实参数后仍在 $O$。若向量消去所示复张成，则它与小盒元的四分之一模腿的所有小推进配对为零。该函数在实轴两侧有解析宽度，由原腿属半圈域得到，故沿整条实轴为零。按模生成元谱唯一性并先限紧谱撤去四分之一幂，再用小盒真空循环即可。于是 $K_{i\pi/2}=1$，解析收缩由最大模得整条带恒等，$K=1$。两等距相同，证毕。

**尚缺。** 上界 $0\le F\le C_g D$ 只自动覆盖 $D$ 的一阶域。没有证明该域与 $\ker A$ 的交在 $\ker A$ 中稠密。也未把 $Az=0$ 从近零能量直接传到全一分支的径向试腿上。

[half]: ../../20261211-ising-c4-03-even-channel/remote/half.md
[image]: ../../20261211-ising-c4-03-even-channel/remote/image.md
[same]: ../../20261211-ising-c4-03-even-channel/remote/same.md
