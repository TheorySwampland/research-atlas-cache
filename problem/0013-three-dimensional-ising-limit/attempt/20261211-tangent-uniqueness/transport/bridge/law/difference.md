# 双代表上两份作用的差

Lacia，t16v，2026-12-12。采用[记录 (1)–(5)](record.md)、[离轴转置](offaxis.md)与 t16x [楔模群](../../../../20261211-ising-kac-fold/modular/wedge.md)的候选输入。先在原列定义向量配对，未假定变化切线的强收敛。此处的形式不先验为自伴算子。

## 双代表及点波

记左右楔代数为 $\mathcal M_+,\mathcal M_-$，二者互为交换子代数。若 $\psi=C\Omega=D\Omega$，其中 $C\in\mathcal M_+$、$D\in\mathcal M_-$ 有界平移光滑，则称这一对为 $\psi$ 的双代表。也允许两者在全部固定阶平移动量图上有共同界，并在所需的分数阶图上保持共同界。真空分离给每一侧的代表唯一。记
$$
       B_\psi=C-D,\qquad W_f(b,Y)=f(Y)v_i ,
$$
$f$ 为固定横紧段上的实二次可积函数，记号省去 $i$。负图取
$\mathcal G_s^*=(\operatorname{Dom}(1+a+b)^s(1+b)^m)^*$，固定 $m$ 充分大。与点波不同，若 $\gamma/2<s<1/4$，
$$
  \boxed{\qquad
          \|W_f\|_{\mathcal G_s^*}\le C_s \|f\|_2 .
        \qquad}                                                     \tag{1}
$$
确实高质量档直接用 $\int|\widehat f(k)|^2dk$ 及 $(1+M^2/(2b))^{-2s}$，由 $2s>\gamma$ 对质量求和。低质量、$b\le1$ 时在 $|k|\le b^{1/4}$ 用 $\|\widehat f\|_\infty\le C\|f\|_2$，余下部分多得 $b^s$，故 $db/b$ 亦可积。$b$ 的任意固定多项式可增加 $m$ 后处理。

双代表的来源为实推进 Gaussian 卷积。给定右楔有界平移光滑元 $X$ 及其模推进 $X_t$，取
$$
    C=\int h(t) X_t\,dt,\qquad
    D=\int h(t+i\pi)(X^\sharp)_t\,dt ,
           \qquad X^\sharp=J X^*J
$$
其中 $h$ 为实轴 Gaussian，允许复系数及固定复位移。由 $U_{i\pi}X\Omega=X^\sharp\Omega$，将 $C\Omega$ 的积分线上移得 $D\Omega$。平移导数至多付实推进的固定指数，与 Gaussian 可积。$C\Omega$ 在原右楔真空腿的平移图内可任意逼近原波。若从左楔出发则向下移线。双代表一方逼近原算子时，另一方范数不承诺共同有界。

## 对称型与二次纵导数

对双代表置
$$
       T_f\psi=B_\psi W_f,\qquad
       S_f^{(j)}\psi=B_\psi b^j W_f,\qquad j\ge0 .
$$
均为负图向量。对实 $f$，有
$$
  \boxed{\quad
       \langle\varphi,S_f^{(j)}\psi\rangle
          =(-1)^j\langle S_f^{(j)}\varphi,\psi\rangle .
          \quad}                                                   \tag{2}
$$
这里 $\varphi=A\Omega=E\Omega$ 也有双代表。平直楔实性对 $(ib)^jW_f$ 成立，见[同楔稿 (2) 的消矩证明](continuation.md#同楔的三种表达)，或先用平移光滑横窗再由 (1) 逼近。故
$$
 \begin{split}
   \langle\varphi,B_\psi b^j W_f\rangle
    &=\langle(C^*A-D^*E)\Omega,b^jW_f\rangle\\
    &=(-1)^j\langle b^j W_f,(A^*C-E^*D)\Omega\rangle .
 \end{split}
$$
这就是 (2)。对平移光滑的双代表，两侧分取纵移导数 $[b,C],[b,D]$ 仍为 $b\psi$ 的代表。于是
$$
             [b,S_f^{(j)}]\psi=S_f^{(j+1)}\psi .                    \tag{3}
$$
尤其 $T_f\Omega=0$，$T_f$ 在此意义对称，且 $[b,[b,T_f]]\psi=B_\psi b^2 W_f$。

令 $\varphi=A\Omega=E\Omega$，$\psi=C\Omega=D\Omega$。在 (2) 的第一行，$C^*\varphi=C^*A\Omega$；直接以 $j=2$ 的型配对得
$$
 \boxed{\quad
    \langle [b,[b,T_f]]\varphi,\psi\rangle
     =\langle b^2 W_f,A^*D\Omega\rangle
            -\langle D^*A\Omega,b^2 W_f\rangle .
      \quad}                                                       \tag{4}
$$
第一项由 $A^*$ 在右楔得到。第二项先以左楔实性将 $\langle E b^2 W_f,D\Omega\rangle$ 换为 $\langle D^* E\Omega,b^2 W_f\rangle$，再用 $E\Omega=A\Omega$。所以混合二次纵导数的实性可在双代表上检验。只需先取 $A$ 为待检右楔算子的伴随作推进磨光，$D$ 为待检左楔算子作独立磨光。对固定磨光宽度取记录极限后，撤磨光仅在 (4) 右端进行，那里用单侧平移图即可。

## 离轴位置与交换子

取实光滑有界剖面 $g$，$H_g=b\mu(g(Y+\cdot))$。对 $H_g\psi$，以 $[H_g,C]$ 和 $[H_g,D]$ 为两侧代表的图极限。即分别在右、左楔以保楔符号的差商取导数，再作实非负剖面线性组合。这里 $H_g$ 保持各固定 $b$ 图并多花一阶 $b$，在半图同样由[离轴稿](offaxis.md)给出。两个差商作用于真空得到同一向量的极限。下式按这种**指定的**作用读取，不要求有界元的双代表对导数仍然成立。

对 $f$ 如上，有
$$
 \boxed{\quad
      [H_g,S_f^{(j)}]\psi
                 = S_{gf}^{(j+1)}\psi+o_i(1)
                              \quad\hbox{于 }\mathcal G_s^*.
        \quad}                                                     \tag{5}
$$
确实 $H_g B_\psi b^j W_f-[H_g,B_\psi] b^j W_f=B_\psi H_g b^j W_f$。在每个 $Y$ 上由质心零
$$
          |\,\mu(g(Y+\cdot))-g(Y)\,|
                              \le \tfrac12\|g''\|_\infty\Lambda^2 .
$$
乘回 $b^{j+1}f(Y)v_i$，甚至只用 $(1+b)^{-m}$ 负图就有
$O_g(h_i^{2-\gamma})\|f\|_2$。二次及更高次 $H_g$ 交换子同法成立，先用固定剖面、固定次数，测试端只付有限阶 $b$ 图。取复 $g$ 可线性分解，注意共轭配对的槽次。

(5) 有一项需谨慎使用的含义。若未来能将此型实现为两个联合谱与横坐标间可逐点限制的核，则对核上的任一谱迁移，输出总位置测度与输入之差须等于总纵动量差乘 $\delta_Y$。这是逐个 $g$ 读 (5) 与 (3) 的结果。仅由本页不能先断言存在这种核或其为零阶分布，更不能由 $g$ 在原点外变化就推出 $[b,T_f]=0$。

## 一组可保双代表的谱乘子

令 $t>0$，取右、左半面边值
$$
          m_t^\pm(\alpha)=\exp[-t\sqrt{\alpha\pm i0}]
$$
其中根在正半轴为正。正半轴上一致，负半轴上的相位互为相反。因边界模不在无穷处衰减，先将 $\alpha$ 端作如下正则化。取 $0<d<1/2,\ \epsilon>0$，改用
$$
       m_{t,\epsilon}^\pm(\alpha)
          =\exp[-t\sqrt{\alpha\pm i0}
                        -\epsilon(\alpha\pm i0)^d].
$$
两侧乘子来自对应实半轴支撑的一次可积核。高端有 $e^{-c_d\epsilon|\alpha|^d}$，零端把常数乘光滑窗扣掉，二幂小档的逆核一次范数按 $O_{t,\epsilon}(|\alpha|^d)$ 求和。整体支撑由各自解析半平面闭合。按此核对 $C,D$ 作纵移卷积，得 $C_{t,\epsilon},D_{t,\epsilon}$，真空腿同为 $e^{-t\sqrt b-\epsilon b^d}\psi$。因此
$$
    \langle T_f\varphi,e^{-t\sqrt b-\epsilon b^d}\psi\rangle
       =\langle\varphi,(C_{t,\epsilon}-D_{t,\epsilon})W_f\rangle.
                                                                   \tag{6}
$$
若初始双代表两者都有任意阶纵移导数，可令 $\epsilon\downarrow0$。确实在每个高档先将任意高次 $\alpha$ 微分因子转到算子，乘子归一化后的有限阶导数只付固定幂，再按二幂求和。该步骤也适用于固定阶平移图。小档上 $0<\epsilon\le1$ 时已有共同可和上盖。故极限仍为双代表。

式 (6) 左端关于 $t$ 是右半平面的 Laplace 型，右端两份算子在负转移上却有相反的实相位。尚未得到沿负实 $t$ 所需的共同估计。若能证明 (4) 左端在所有固定双代表上趋零，可接 t16y [应力方向 (2)–(3)](../../../../20261211-scale-rigidity/mirror/real.md) 所需的混合实性部分。仍需相应的紧性与全外部生成。
