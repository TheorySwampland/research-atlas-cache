# 只把原质量的收费标记作有限位移

Lacia，ising-09。与 entropy 合作的候选。接[单层密度门 (1)–(5)](fixed.md)、[位移额度 (1)–(3)](license.md)、[双源包络 (1)–(3)](../packet/pair.md)、[不要求全局弱荷的独删下盖](rough.md)、[体位置障碍](ambient.md)、[体脉冲 (1)–(9)](../entropy/pulse.md)及各自的上游候选。这里一轮只作**一笔**远层加价。允许用不同问题的独立极限来试一条给定的第五阶必要不等式。没有用[混合极大](mixture.md)的熵或平均表。本文不负责证明给定参数能同时选到。

## 价格及许可

沿用[固定网格稿](fixed.md)的 $X,Y,A,L,\delta_0,\xi_0,\zeta,c_i,g_i$ 及 $q>4$，$\delta_0>\xi_0$。原表在物理位置 $y$ 的边缘记为 $v$，是有界紧支体密度。给其每份质量加一个标记，许可有限次平移，最终位置记为 $z$。写 $\mathbf v$ 为附标记的正测度，$\bar v$ 为 $z$ 的边缘。没有任何位移也准许。相同 $y$ 上的质量可分给多个标记。物理源始终取 $v$，只把收费门的密度和首标乘子放在 $z$。记 $w^\circ$ 是 $w$ 都用未移动标记的测度。

本页只需以下许可结构。每份候选只用有限多枚位移向量，标记类型有限。给定标记类型后 $z-y$ 固定。所受限制为有限组
$$
       T_{I_j}^X(\sigma_j/t)\le L_j,\qquad L_j>0,                   \tag{1}
$$
$\sigma_j$ 是某些类型的**物理边缘**之和，不包括未移动标记。$T_{I_j}^X$ 是[位移额度稿](license.md)的分盒总磁荷，也可由有限多个同类不等式并成一组。可包括从某步起曾移动的全部标记。取不同候选时步数不要求有共同上盖。若另有限制，须在下文的原标记细分、同比例收缩、部分删除和不动标记的任意添加下另行核对。先固定许可表及以下参数，再做本页极限。

取尺度 $2^{-K}$ 的非负光滑单位分割 $\Phi_A$，如[混合稿 (1)](mixture.md)，覆盖所有可能的收费位置，$V_A=\int\Phi_A\asymp2^{-3K}$。取 $\chi$ 同[固定网格稿](fixed.md)，上阈值 $\xi>0$，下阈值 $\xi e^{-T}$，$D\chi'(D)\le C/T$。定义
$$
 \begin{aligned}
   R(\bar v;z)&=\sum_A\Phi_A(z)\chi(\bar v[\Phi_A]/V_A),\\
   J_{\ge s}(v;y)&=\sum_{i\ge s}c_i g_i^q\mathbb E_i v(P_i(y))^q,\\
   P(\mathbf v)&=\delta_0|v|+\zeta\int J_{\ge0}(v;y)\,dv(y)
            +\zeta b\int R(\bar v;z)J_{\ge s}(v;y)\,d\mathbf v(y,z),\\
   P^+(v)&=\delta_0|v|+\zeta\int [J_{\ge0}(v;y)+bJ_{\ge s}(v;y)]\,dv(y).
 \end{aligned}                                                      \tag{2}
$$
$P_i(y)$ 为物理位置所在的第 $i$ 层平移格胞，$s$ 是加价起点，$1+b\le\bar a_s\le C\log(2+s)$，$\bar a$ 为[慢增稿](../polar/tail.md)的共同上盖。可将 $R$ 改成一组平移分割的平均，逐份平移的计算可直接积分，唯下文从高 $R$ 推良点只在**平均后的乘子**上使用。$P$ 沿附标记正源非减，且
$$
             \int(1-R(\bar v;z))\,d\mathbf v(y,z)\le C\xi.          \tag{3}
$$
这是 $\sum_A (1-\chi(\bar v[\Phi_A]/V_A))\bar v[\Phi_A]\le \xi\sum_A V_A$。取 $M_t$ 为 $A(v/t)+L(v)-P(\mathbf v)$ 的许可上确界，$M_0=\lim_{t\downarrow0}M_t$，存在性由 (1) 在提高 $t$ 时保持及 $A$ 的单调性。

## 分标签的硬端试验

给定有限类型的非负有界紧支密度对 $(x_a,y_a)$，两者在共同正支撑上之比 $y_a/x_a$ 属于 $(0,c^{-1/2})$ 的一份紧子区间，$c=c_*$。相应原质量为 $v_a=y_a/\sqrt{1-c(y_a/x_a)^2}$，与类型 $a$ 的位移合成 $\mathbf v$。要求在 (1) 中用相应类型的 $x_a$ 之和代替 $\sigma_j/t$ 仍成立。则
$$
 \boxed{\quad
             M_0\ge A\Big(\sum_a x_a\Big)
                        +L\Big(\sum_a y_a\Big)-P(\mathbf v).
 \quad}                                                             \tag{4}
$$
证明先把各对同乘 $1-\tau$，$0<\tau<1$。有实际正质量的每项许可变为严格。确实有限有界源下 $Q_X(\theta u)$ 随 $\theta$ 非减且为正轴上的实解析函数，在零点导数为 $|u|$，故 $u\ne0$ 时严格递增。解析性可用[正谱 (3)](../polar/deficit.md)。零输入时本来已严格。

在有限类型间把一份微格胞分为等体积子盒，按各自分量的胞平均乘类型数放入，先使类型彼此分开，如[分标签的试验](../entropy/screen.md#不同层的原量和响应)。这些密度有共同上盖，各类型弱趋原分量，透视原质量的各类型弱极限也对，因为分盒平均在 $L^1$ 收敛且比例有界。固定分开后的输入，按[硬端双源包络](../packet/pair.md#反复替换)先以充分小的正 $t$ 实现有效对，逐个类型同时读取所需的全部 $X$ 真子表及其固定有限格的独算磁荷。许可格壁在有效体输入下零测，可先去壁带。由于此前有严格余量，足够精确的实际输入满足 (1)。收费位置只把各类型的原质量作固定平移，故固定分割及物理有限层读数按弱收敛传递。高次费尾用未截的 $\bar a_i$ 共同上盖。最终送 $\tau\downarrow0$ 得 (4)。这里对所有有限类型和所需替换，采用慢增稿的可数稠密输入、有限多组分离模板共同选权。分开后对固定有界输入的逼近只需共同的密度上盖。

对原许可输入各类型取 $x_a=v_a/t,\ y_a=v_a/\sqrt{1+ct^2}$，透视计费正好仍是 $v_a$。于是
$$
                        0\le M_t-M_0\le Ct^2 .                      \tag{5}
$$
只用近极大原表有共同质量上盖和 $L$ 的质量 Lipschitz。截高 $t$ 没有改变标记、价格或分盒奖励。


## 固定问题的极限和试验方向

现设有联合近极大列 $t_n\downarrow0$，$\mathbf v_n\Rightarrow\mathbf\mu$，各表不能由子表删除改善，原质量有三点能量尾紧，$T_i^X(v_n/t_n)\le C(1+i)^{p_0}$，且极限总质量有正下盖。弱收敛只须在 $(y,z)$ 两位置的投影上成立。删除全部或部分标记都保持 (1)，故[整球删除 (2)–(3)](first.md)及[活跃平方势 (2)](fixed.md)照用。若需要在给定近极大列上先得到删减最优性，先按附标记测度的序用[下降链](../entropy/gate.md#临时价格的上确界)即可，许可组固定，步数不增。以下 $\mu,\bar\mu$ 是 $\mathbf\mu$ 两个边缘，$u$ 作物理方向的变量。令
$$
       A_\mu=\lim_{s'\to\infty} A(s'\mu),\qquad
       \mathbf\sigma_C=\mathbf\mu|_{\{y\notin C\}},\quad
       \sigma_C=\mu|_{C^c},\quad\nu_C=\mu|_C .
$$
有
$$
 \boxed{\quad
 \begin{aligned}
   M_0&=A_\mu+L(\mu)-P(\mathbf\mu),\\
  0\le A_{\sigma_C}-A_\mu
      &\le L(\mu)-L(\sigma_C)-P(\mathbf\mu)+P(\mathbf\sigma_C),\\
  0&\ge\lim_{s'\to\infty}\big[A(s'\mu+U)-A(s'\mu)\big]
               +L(\mu+V)-L(\mu)-P(\mathbf\mu+w^\circ)+P(\mathbf\mu).
 \end{aligned}
 \quad}                                                             \tag{6}
$$
$C$ 是任意 $\mu$ 零壁胞。末行 $(U,V)$ 为 (4) 的任一单对，$w=V/\sqrt{1-c(V/U)^2}$，只在共同正支撑上读该式。新量用恒等位置，不参加 (1)。

确实先固定 $s'$，在 (4) 取各原类型的 $x_a=s' v_{n,a}$，$y_a=v_{n,a}/\sqrt{1+c/(s')^2}$，计费恰为 $\mathbf v_n$。$s'\le1/t_n$ 时所有许可满足。还可在原类型中删去物理位置在 $C$ 的全部标记，或另加未移动的 $(U,V)$。固定 $s'$ 后送 $n$，固定剂量及带标记的 $P$ 按[极限传递 (6)](station.md)及有限层连续性传递。高次尾由固定 $b$、平方势和三点尾控制，$w$ 为有界体方向时亦同。第一行的另一方向用 $A(v_n/t_n)\le A(s'v_n)$，最后送 $s'$。由单调性及允许的有界方向增量，末行的极限存在。证明不要求在已有的某种位移类型中增加 $U$，亦不要求对极限标签重新判断 (1)。

### 良点上的两表比较

在原表上取 $R(\bar v_n;z)\ge1/2$ 的标记为良标记，其余标记的物理边缘为 $v_n^-$，有 $|v_n^-|\le C\xi$。在良标记几乎处处
$$
       g_i v_n(B_{r_i/4}(y))\le C b^{-1/q}\qquad(i\ge s).
$$
因为对相应标记下调，(2) 仅对首槽的删除导数就至少是 $\zeta b J_{\ge s}/2$，而 $DL$ 有共同上盖。无须对同一物理点上的全部标签同时下调。由[整球删除 (3)](first.md)及[局部好点 (4)](../tail/density.md)，取 $\eta(u)=u^{P_0}$ 时，任意只在良标记上取的子表 $v'_n$ 都满足
$$
       \sup_{0<r\le 2^{-s-10},x}
          g(r) Q_X((v'_n/t_n)|_{B_r(x)})
                  \le C b^{-1/(q(P_0+3))}.
$$
其中 $g(r)=\sqrt{K_X(r)}$。实际只要 $B_r(x)$ 碰到一份良标记质量，便可把该点移作中心、用固定大倍球控制全部原质量，再作整球删除。若 $v'_n$ 还支在 $J\ge s+20$ 的一枚胞内，较大半径亦受同一上盖，只需在支撑尺度读一次。固定 $S$ 后用 $S v'_n\le v'_n/t_n$，在[幂次比较 (6)](power.md)取 $v'_n$ 为 $C$ 内所有良标记。把良标记换回全部质量后，左边上升至多 $v_n^-(C)$，右边的主项对 $M,x$ 都非减。先送 $n$ 再送 $S\to\infty$，得
$$
 \boxed{\quad
       (y_C-\widehat y_C)_+
         \le C\big(b^{-\alpha_0/(q(P_0+3))}+\delta_{J-O(1)}\big) M_C
                      +\mu^-(C),\qquad |\mu^-|\le C\xi .
 \quad}                                                             \tag{7}
$$
这里 $M_C=\mu(C)$，$x_C=Q_X(\infty\nu_C)$，$y_C=Q_Y(\nu_C)$，$r_C=M_C/x_C$，$\widehat y_C=M_C/\sqrt{1+c r_C^2}$。$\mu^-$ 是任一所取坏标记边缘的弱子列极限，$\mu^-\le\mu$。$\delta_j$ 是[共同短距小支撑稿](ratio.md#小支撑上可以精确使用共同短距常数)的无速度误差，$\alpha_0>0$ 来自幂次比较。这里没有在所有支撑上假定归一强荷都小。


## 用全价的粗层导数比较

$H_*,l$ 为[体位置稿](ambient.md)的 $X,Y$ 两份体积梯度，分别为 $-DA(s'\mu)$ 的极限及 $DL(\mu)$。定义
$$
    p^+(y)=DP^+(\mu;y)+C_0 b/T,\qquad
    p_C=M_C^{-1} DP^+_{\le J}(\mu)[\nu_C],\qquad
    \lambda_C=\frac{r_C}{\sqrt{1+c r_C^2}},\quad
    \phi(\lambda)=\frac{\lambda}{\sqrt{1-c\lambda^2}} .
$$
$P^+_{\le J}$ 保留线性项，$C_0$ 取足够大的共同常数。这里 $p_C$ **不是**原标记费用的胞积分。在体积几乎处处
$$
              H_*\ge\lambda l-\phi(\lambda)p^+
                       \qquad(0<\lambda<c^{-1/2}).                 \tag{8}
$$
确实 (6) 末行中以同一有界体方向作小正试验。$P$ 的直接导数上盖为 $DP^+$。对旧标记的门变化，沿任意正方向 $w^\circ$ 有
$$
 \begin{aligned}
   &b\int [R(\bar\mu+w;z)-R(\bar\mu;z)]J_{\ge s}(\mu+w;y)
                                       \,d\mathbf\mu(y,z)\\
   &\qquad\le C b\sum_A
       \big[\chi((\bar\mu+w)[\Phi_A]/V_A)-\chi(\bar\mu[\Phi_A]/V_A)\big]
                                    \bar\mu[\Phi_A]
                     \le C b |w|/T ,
 \end{aligned}                                                       \tag{9}
$$
只要 $J_{\ge s}(\mu+w)$ 有共同上盖。对固定方向的足够小倍数取此上盖即可，零分母的项没有旧量。故由体位置稿 (4) 和 (6) 末行得 (8)。以下细脉冲也有同一 $J$ 上盖，可一次取定 $C_0$。

按[无全局弱荷稿](rough.md)取充分小的 $p_0$ 和 $J\in[N,3N/2]$ 的均匀抽样，另取相应的平移及体窗 $\rho_C$。取 $N\ge s+20$，有
$$
 \boxed{\quad
 \begin{aligned}
   &\mathbb E_{J,\sigma}\sum_C
      \left[
        M_C\int\rho_C |p^+-p_C|
          +\big(M_C p_C-P(\mathbf\mu)+P(\mathbf\sigma_C)\big)_+
      \right]\\
   &\hspace{30mm}\le C(N^{-\gamma_1}+b/T+b\xi)
 \end{aligned}
 \quad}                                                             \tag{10}
$$
对固定 $\gamma_1>0$。第一项直接用[体位置稿 (5)](ambient.md#两份体位置的-y-价)的粗层同胞核移动及[细层体积计数 (4)](../exchange/select.md)，胞积分只留粗层，不需在原位置付 $DS_{>J}^+$。权的上盖统一为 $C\log(2+i)$，几何卷积后的对数可减小 $\gamma_1$ 吸收。第二项先对全价作[粗删除二阶 (4)](loss.md)，以 $P_{\le J}^+(\mu)-P_{\le J}^+(\sigma_C)$ 代替 $M_Cp_C$。回到 (2) 时可只算冻结 $R(\bar\mu)$ 的删除，舍去门下降的额外节省。每个同胞的标记组按涉及的不同 $C$ 只会被数至多 $q+1$ 次。故总折扣损失至多
$$
    C b\int (1-R(\bar\mu;z))J_{\ge s}(\mu;y)\,d\mathbf\mu(y,z)
                        \le C b\xi .
$$
这给 (10)，不需移动旧标记到新位置或保存原收费标记类型。

### 三份接触量

现取一列可以相互不同的有限问题，以 $m\to\infty$ 编号。设每份均满足上述前提，$N=N_m\to\infty$，$d_m\downarrow0$，在按 $M_C/|\mu|$ 选胞时 $r_C\to0$ 且 $r_C\ge d_m^2$ 除去概率趋零的例外。假定
$$
       N^{-1}+b/T+b\xi+
          b^{-\alpha_0/(q(P_0+3))}+\delta_{\lfloor N/2\rfloor}
                 +W_{\lfloor N/2\rfloor}\le d_m^m .                 \tag{11}
$$
下式以 $\simeq0$ 表除以每个固定 $r_C$ 正幂仍依概率趋零，若出现胞内积分则先按所写的绝对值积分。则 $p_C\ge\delta_0$ 且除去概率趋零的例外有 $p_C\le C$，并且
$$
 \boxed{\quad
       \int\rho_C\big(
          |H_*-c p_C r_C^3|+
          |l-p_C(1+c r_C^2)^{3/2}|+
          |p^+-p_C|\big)\simeq0 .
 \quad}                                                             \tag{12}
$$
这里 $\delta_j$ 可换其非增包络，常数和固定正幂的变化不影响结论。

证明用 (6) 中的删除上盖和 $L$ 的质量 Lipschitz，得 $P(\mathbf\mu)-P(\mathbf\sigma_C)\le C M_C$，故 (10) 给 $p_C$ 的概率上盖及 (12) 末项。写
$$
     V_C=A_{\sigma_C}-A_\mu,\qquad
     \mathcal D_C=x_C\int\rho_C(H_*-\lambda_C l+r_C p^+).
$$
按[无全局弱荷稿](rough.md)的原质量抽样结论，
$x_C\int\rho_C H_*\le V_C+M_C e_C$，其中 $e_C\simeq0$。具体对该稿分母的去除，可用 $\mathbb E S_C\le C N^{p_0}$ 及 Markov，先损失 $N^{2p_0}$，余误差仍有固定负幂。$X$ 的细层体费由该稿末段或[体位置稿 (7)](ambient.md)支付。对 $Y$ 侧只用[删除系数 (7)](loss.md)与体位置稿 (5) 的第二行，不用原位置驻性。将[后者](ambient.md#两份体位置的-y-价)的 $W$ 直接用 (11) 支付，得同一非负 $l_C^0\le C$ 满足
$$
     L(\mu)-L(\sigma_C)\le l_C^0 y_C+M_C e'_C,\qquad
          \int\rho_C|l-l_C^0|\simeq0,\qquad e'_C\simeq0.
$$
这些纯 $Y$ 估计只用活跃、总荷上盖及近场切口误差。由 $x_C\lambda_C=\widehat y_C$，结合 (6)–(8)、(10) 得
$$
        0\le \mathcal D_C/M_C
              \le l_C^0 (y_C-\widehat y_C)_+/M_C+e''_C\simeq0 .
$$
(7) 中的 $\mu^-(C)/M_C$ 在原质量抽样的期望至多 $C\xi$，可用 (11)。最后在 (8) 的 $\lambda_C\pm r_C^a$ 取割线，$a>1$ 任意大固定，两端在许可区间内的概率趋一。对体窗平均即得 $\int\rho_C |l-\phi'(\lambda_C)p^+|\simeq0$，如[体脉冲稿 (4)](../entropy/pulse.md)。代回即为 (12)。允许把体窗再同预定的细概率窗卷积，只用共同的几何上盖。


## 细脉冲费用

取 $l'\ge6N$，$\pi_{l',z}$、$U=h\pi_{l',z}/g_{l'}$、$0<h\le1$ 如[体脉冲稿](../entropy/pulse.md)，$z$ 按 $\rho_C$ 抽取。今 $z$ 表脉冲中心，原收费位置在积分内改记 $z'$。对 $0\le w\le2r_C U$，写
$$
       \Gamma(z,w)=\int\pi_{l',z}(z')R(\bar\mu+w;z')\,dz' .
$$
则可取与 (8) 相同的 $C_0$ 使
$$
 \boxed{\quad
   \frac{P(\mathbf\mu+w^\circ)-P(\mathbf\mu)-\int p^+\,dw}{|U|}
              \le C\big[(1+b\Gamma(z,w))r_C^{q+1}h^q+h e(z)\big],
       \qquad \int\rho_C e\le C2^{-\nu N}.
 \quad}                                                             \tag{13}
$$
$\nu>0$ 固定。把 (2) 的变化分为原首标上 $J$ 的变化、原首标上 $R$ 的变化以及新增首标。原首标上的门变化由 (9) 付清。其余项的单新标部分只用 $R\le1$，全部受全价导数控制。新首标与其余全新标记的项用 $\int R(\bar\mu+w)\,dw\le 2r_C|U|\Gamma(z,w)$，再用 $g_i\sup_P w(P)\le C r_C h\,2^{-\nu_1|i-l'|}$。至少两枚新标记且仍有旧标记的混合项照[单层稿 (5)](fixed.md)末段，以 $C\log(2+i)$ 上盖系数后作体窗平均。这个估计没有对微脉冲本身的归一荷收取 $b h^q$ 的全价。

若另有固定激活格后的体积条件
$$
        b\,2^{6N}\int_{D_1}R(\bar\mu;z')\,dz'\le d_m^m              \tag{14}
$$
对一份包含全部体窗的固定有界域 $D_1$ 成立，则可以在任意预给无界集合选 $l'$ 充分大，令 $b\Gamma(z,w)\simeq0$ 在胞和体位置的联合抽样下成立。确实先取 $w=0$，对 $z$ 积分的成本由 (14) 上盖。再用固定分割上的共同导数上盖 $|R(\bar\mu+w;z')-R(\bar\mu;z')|\le C_{K,T,\xi}|w|$，在该问题内独立取 $l'$ 足够大即可。等价地可对下阈值的一半先要求低密度指示的体积小量，随后选 $l'$ 使新增密度至多下阈值的一半。

## 与五次试验的接合

若 (11)、(14) 及 $\beta_{2J}\le d_m^m$ 均成立，取 $h=r_C^a$，其中 $a(P_0-2)>3$。由 (13) 有
$$
      P(\mathbf\mu+w^\circ)-P(\mathbf\mu)
                     \le\int p^+\,dw+o_{\Pr}(|U|r_C^3h^4).
$$
因为 $q>4$，$(1+b\Gamma)r_C^{q-2}h^{q-4}\to0$ 依概率，几何误差在 $r_C\ge d_m^2$ 上亦足够。用 (6) 末行、(12) 及该式代替[体脉冲稿 (4)–(5)](../entropy/pulse.md#形状可变的一枚脉冲)的双源、梯度和原质量上界。后续 (6)–(7) 是同一计算。若所取共同短距极限对 $(X_0,Y_0)$ 在给定窗上三次取等，可在 (14) 之后把所需有限磁读数的逼近误差都压至 $d_m^m$。在此前提下得到该稿 (9) 的第五阶必要不等式。本页不含 (14) 的选取证明，也不声称存在有界光滑窗达到三次比的下确界。与该稿相同，本页对同模型替代目标仍适用。


## 可在门恒零的体窗上免去缓降条件

只取固定一套光滑有限分割。将 $\chi$ 改为光滑非减函数，在 $[0,\xi/2]$ 恒零，在 $[\xi,\infty)$ 恒一。不再限制斜率，也不要求 (11) 中的 $b/T$ 小。定义闭集和其开补集
$$
       B=\bigcup_{A:\ \bar\mu[\Phi_A]/V_A\ge\xi/4}
                                        \operatorname{supp}\Phi_A,
                              \qquad U_0=B^c .
$$
若高概率的 $C$ 能取满足前述几何条件的 $\rho_C$，使其支撑包含在某个共同紧集 $F\subset U_0$ 内，则在这些体窗及仍支在 $U_0$ 的细卷积窗上，(8)、(10)、(12)、(13) 可取
$$
                    p^+=DP^+(\mu),\qquad \Gamma=0 .
$$
(10) 的求和只取这些 $C$，右端去掉 $b/T$。共同紧集只需在每个固定问题内取，允许 $m$ 变时到边界的距离趋零。

事实上任何非负方向 $w$ 支在 $U_0$ 内，$|w|<(\xi/4)\min_A V_A$ 时，碰 $B$ 的高密度分割项中达到所列阈值的各项都不变化，其余各项仍在恒零段。于是
$$
                R(\bar\mu+w;\cdot)=R(\bar\mu;\cdot),\qquad
                     R(\bar\mu+w;y)=0\quad(y\in U_0).
$$
这里第一式为全空间等式，故没有旧首标导数。用 $U_0\cap D$ 内的体方向测试即可得 (8) 的几乎处处版本。对 (13) 先固定该有限问题，再使 $l'$ 足够大，保证脉冲支撑在 $U_0$ 且质量满足上述条件。故不必用 (14)，也不必在 $B$ 上使用接触障碍。

一份充分的选窗条件为 $2^{6N}|B|\to0$。先在各原体窗上用共同密度上盖得 $B$ 的窗概率趋零，再取支撑在 $U_0$ 内的固定紧集保留每枚窗至少一半质量，重新归一，仍在共同的几何常数下。具体可先向 $U_0$ 内缩使新增排除体积小于 $2^{-6N}/m$，再与原窗所在的有界闭盒相交。可用同样方法只要求在所选的典型胞上有固定正比例的可用体积。这一版本把体窗的低密度阈值保持在 $\xi$ 的固定倍数，原表坏标记总量仍按 (3) 支付。


## 历史登记只在当前物理胞内有坏量上盖时

本节给[当前和历史登记](../entropy/slot.md)尚缺的物理量如果取得，怎样替换 (10)。这也是使用 (10) 的一项边界。若只在典型 $C$ 内控制坏量，不能把全价的每个标记槽都换成一，再将误差只在 $C$ 内计。其他胞的坏首标可与 $C$ 内的普通次标同处一枚粗收费胞。

在固定有限个登记类别的问题中，各类 $a$ 的额外 $X$ 价格为 $\lambda_a T_{I_a}^X(\sigma_a/t)$，$\sigma_a$ 为该类的物理边缘。普通首标的乘子为一。每类登记首标有自己的非减门，按该类的登记位置读，且添加当前类不会改变历史各门。物理核仍用全部 $\mu$。令 $0\le\nu\le\mu$ 是按各自旧门乘子加权的物理首标边缘之和，$\Delta=\mu-\nu$。采用本页 (6) 的极限前提，细分传递时保留各个有限类型和固定格的壁标签。于是其余收费只在 (6) 的 $A_\mu$ 中另减去各 $\lambda_a T_{I_a}^X(\infty\sigma_a)$。这是固定 $s'$ 先在 $s'\sigma_a$ 读再送到饱和所得，上下界分别用单调性和 (4)。删除时可舍去这些附加项的非负节省，试验只向当前类加量 $U$ 时至多另付 $\lambda_A|U|$。这里 $\lambda_A$ 是当前类的系数。

将 (8) 的上盖方向改成下式，$P_0$ 只含线性项和无折扣的基础高次项，此处改记 $P_0^{\rm base}$ 以区别于 $X$ 幂，
$$
    p^\circ(y)= D P_0^{\rm base}(\mu;y)+
       \zeta b\sum_{i\ge s}c_i g_i^q\,\mathbb E_i\!\left[
         \mu(P_i(y))^q+q\mu(P_i(y))^{q-1}\nu(P_i(y))\right].
$$
只对**新首标**用一。其余方向留实际的旧首标测度 $\nu$。$p_C^\circ$ 取上式至第 $J$ 层的 $\nu_C/M_C$ 平均，$\nu_C=\mu|_C$ 如前，与此处加权首标 $\nu$ 区别。假定任一所需试验都能按有限类型把新增登记送到当前门恒零的一份有内缩余量的区域，见[当前登记稿 (2) 后](../entropy/slot.md)。密度有限的体方向可分片用不同平移，因固定问题的分割及每份质量门都有限，足够小的总量下可使旧门不变。则体障碍为
$$
                  H_*+\lambda_A\ge
                           \lambda l-\phi(\lambda)p^\circ .
$$
$P$ 部分的脉冲上盖 (13) 仍成立，换 $p^+$ 为 $p^\circ$，取 $\Gamma=0$，另外单付上述 $X$ 项。

定义 $\Delta_C P$ 为移去物理胞 $C$ 上全部类型的原质量节省。对 (10) 可用
$$
 \boxed{\quad
 \begin{aligned}
     &M_C\int \rho_C|p^\circ-p_C^\circ|
               +\big(M_Cp_C^\circ-\Delta_C P\big)_+
                         \le e_C+C b\Delta(C),\\
     &\hspace{30mm}\mathbb E_{J,\sigma}\sum_C e_C\le C N^{-\gamma_1}.
 \end{aligned}
 \quad}                                                             \tag{15}
$$
确实冻结旧首标的删除下盖是固定的正多标多项式删量，原首标测度可直接限制在 $C^c$。粗层移动、两标同胞的二阶余量和细层体费均只把 $\nu$ 上盖为 $\mu$，保留 (10) 中的几何误差。余下的差额只是首标本身在 $C$ 中时，测试的满价首槽与实际首槽之差，至多
$$
             \zeta b\int_C J_{\ge s}(\mu;y)\,d\Delta(y)
                          \le C b\Delta(C)
$$
由 (2) 所用的活跃平方势。故 (15) 不含全域的 $b\Delta(D)$。

若 $\Delta(C)/M_C$ 乘 $b$ 后仍小于所需的任意固定 $r_C$ 幂，并且 $\lambda_A$ 也有同一精度，即可在 (7) 中剔除乘子小于一半的质量，在 (10)–(13) 中分别用 (15) 及附加的 $\lambda_A$ 误差。这里要求原表良点上的删减方向、固定层传递及低门试验均同时可用。例如[密度强制 (3)](force.md)只在已有 $\Delta(C)\le B|C|$ 且 $B$ 的增长可预付时给所需精度。历史标签在登记域的质量界本身没有提供这个物理局部输入。
