# 短距回返时，最坏正源的比较包络恰有两个分支

采用[任意正源容量](continuum.md)及[稀疏代换](../zero/ultraviolet.md)的输入。$d=2,3$，读平面或体上的正源，$\mathscr P_d$ 为全部非零非负光滑紧支窗。$Q_X$ 为磁荷。以下的回返是假设，文末解释其存在范围。首次比较只需一个方向的有限性。

**定理。** 取实际切线的两份正常数倍 $U,V$，满足
$$
         \sup_{r>0}g_V(r)/g_U(r)<\infty .
$$
假定有 $l_j\downarrow0,c_j>0$，使
$$
        U(l_j\,\cdot)/c_j\ \Rightarrow U,\qquad
        V(l_j\,\cdot)/c_j\ \Rightarrow V .                         \tag{1}
$$
两边使用**同一个**磁单位。令
$$
       A(t)=\sup_{f\in\mathscr P_d}\frac{Q_U(f)}{Q_V(t f)},\qquad
       a=\inf_{t>0}A(t).
$$
则
$$
    0<a<\infty,\qquad
        \boxed{\quad A(t)=\max\{a,1/t\}\qquad(t>0).\quad}           \tag{2}
$$
特别地 $a$ 是使 $Q_U(f)\le a Q_V(f/a)$ 对所有非负窗成立的最小正数，并有
$$
                     a\asymp \sup_{r>0}\frac{g_V(r)}{g_U(r)} .       \tag{3}
$$
常数对允许的场及其固定正倍数统一。一般 $a$ 未知，(2) 给精确形状，(3) 给尺度控制。

## 稀疏复合

对 $h,v\in\mathscr P_d$ 和 $b>0$，取同一列的 $c_l=c_j$，以[短距代换式 (5)](../zero/ultraviolet.md)的中心和规则构造 $v_l$，经验测度趋于 $b v\,dx$。源中使用 $h$。从 (1) 和二点传递，$c_l$ 可比于 $g_U(l)$ 和 $g_V(l)$。对 $Z=U,V$ 及固定 $t>0$，
$$
             Q_Z(t v_l)\ \longrightarrow\
                                  Q_Z(b Q_Z(t h)\,v).              \tag{4}
$$
这里必须传递一条额外的磁腿，不能只用无源配分收敛。下面给出所需补充。

先按短距稿对实指数权做代换，分母始终为正。$i$ 处取 $W_i$ 为单个权除以其均值，考虑 $\prod W_i$ 的均值和磁读数。均值趋于 $E\exp Z(b Q_Z(th)v)$。为取磁读数，把[阵列稿 (4)](../zero/array.md)中 $k$ 点的所有条件投影置于同一固定大体盒的内部。原格上先按各小盒外资料作投影不改变磁荷，因为外端自旋可任意远。整个固定大盒的磁泛函对一次绝对矩有一致常数界，由[原格首项 (2)][mag]和探针单位换算。因此每一子项的磁读数误差仍可按 (4) 同一上盖求和，单多出固定盒常数。实权选定后 $Q_{Z(l\,\cdot)/c_l}(th)$ 一致有界。对固定阶 $k$ 的主项，多一枚无穷远磁腿的分离核仍在互异构形上连续，按[磁荷定义 (2)–(3)][mag]可用大而固定的外标一致逼近。为此先给每一枚互离内标各留固定小缓冲，条件均值上盖付固定常数，使用大盒首项公式后再放远。近碰撞区用同一最近点图估计，$2p\beta<d$；正是同一泛函界将原有的绝对矩上盖带给磁读数。故其和趋于 $\mathcal L_Z(\exp Z(b Q_Z(th)v))$。除以均值即得 (4)。

## 包络的不动点

由[容量比较 (2)](continuum.md)及单调凹性，$A(t)$ 有限。凹性只沿正射线需要，来自给定非负场下的 GHS 后取无穷远系数，也可直接用[正实部表示][pick]的 $Q_V(tf)/t$ 非增。由弱场及任一固定正窗无限剂量的极限，$A(t)\ge1/t$ 且 $a>0$。$A$ 非增且 $tA(t)$ 非减，故局部连续。

取 (4) 代入 $Q_U(v_l)\le A(t) Q_V(t v_l)$，选 $b=1/Q_U(h)$，得到
$$
          Q_U(v)\le A(t)\, Q_V\left(
                      \frac{Q_V(t h)}{Q_U(h)}v\right).
$$
在 $h$ 中取上确界序列，无需取到极值。由连续性有 $A(1/A(t))\le A(t)$，反向由弱场给出，因此
$$
                              A(1/A(t))=A(t) .
$$
送 $t\to\infty$ 得 $A(1/a)=a$。$A$ 非增控制其右边，$tA(t)$ 非减控制其左边，即得 (2)。

对 (3)，所有 $t$ 在同一正平台窗上取无限剂量极限，由[容量稿 (4)](continuum.md)得下盖。上盖亦可直接从容量公式得到。记 $L=\sup g_V/g_U$，不需 $L\ge1$。若 $0\le\nu\le f\,dx$ 且 $\mathcal E_U(\nu)\le|\nu|$，则 $\nu/L$ 适用于 $\mathcal C_V(f/L)$。故 $A(1/L)\le C L$，有 (3)。

## 伸缩的精确夹逼

令 $X$ 是有短距回返的场，即 $X(l_j\,\cdot)/c_j\Rightarrow X$。对 $\lambda>0$，将 $(U,V)$ 分别取为 $(X(\lambda\,\cdot),X)$ 和反向，(1) 自动保持。定义
$$
   M_X(\lambda)=a(X(\lambda\,\cdot),X),\qquad
   L_X(\lambda)=1/a(X,X(\lambda\,\cdot)),
$$
为免与特征函数混淆，本文只在本节用 $M_X,L_X$ 表示这两个常数。则对全部 $f\ge0$，
$$
  L_X(\lambda) Q_X(f/L_X(\lambda))
        \ \le\ Q_X(f_\lambda)\ \le\
                M_X(\lambda)Q_X(f/M_X(\lambda)).                   \tag{5}
$$
两端均为最佳常数。函数 $b\mapsto b Q_X(f/b)$ 非减，对非零正窗严格增加，这可由小剂量三阶项严格非零及正实部表示，或由正轴解析性与无限剂量有界推出。因而
$$
 \begin{aligned}
 L_X(\lambda)&\le M_X(\lambda),\\
 M_X(\lambda\mu)&\le M_X(\lambda)M_X(\mu),&
 L_X(\lambda\mu)&\ge L_X(\lambda)L_X(\mu),\\
 M_X(\lambda)&\asymp\sup_{r>0}\frac{g_X(r)}{g_X(\lambda r)},&
 L_X(\lambda)&\asymp\inf_{r>0}\frac{g_X(r)}{g_X(\lambda r)} .
 \end{aligned}                                                      \tag{6}
$$
例如对 $P_X(f)=-[t^3]Q_X(tf)$ 有 $M_X^{-2}P_X(f)\le P_X(f_\lambda)\le L_X^{-2}P_X(f)$。对充分大 $\lambda$，两个最佳常数均以严格正幂增长。只用平面正源时，任意 $\lambda>1$ 由[拉开单调性][open]有 $L_X(\lambda)\ge1$。

若体窗下某一倍率有 $M_X=L_X=b$，则 $Q_{bX(\lambda\,\cdot)}=Q_X$，由[磁荷恢复][mag]得 $bX(\lambda\,\cdot)$ 与 $X$ 同律。若二、三倍各自取得等号，则该条切线尺度协变。相同论证可用[平面重建][reconstruct]配合平面磁荷恢复，但仅知道平面磁荷需另给恢复步骤，本文的体窗结论不调用它。

## 回返存在于何处

固定探针方差一的实际切线紧集在任意归一伸缩下封闭，伸缩为连续群作用。取缩小二倍的非空极小闭不变集，其中每点都有沿二幂的回返，故至少一条实际切线满足本节 $X$ 的前提。若已给尺度协变，所有倍率的回返更是直接的。没有证明 (6) 的上下常数相等，亦没有由回返性排除不同轨道。

[mag]: ../../20261211-tangent-uniqueness/transport/charge.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[open]: ../../20261211-conformal-locality/choice/magnetic/opening.md
[reconstruct]: ../../20261211-tangent-uniqueness/fk/single.md
